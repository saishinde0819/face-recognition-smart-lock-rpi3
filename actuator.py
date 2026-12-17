import time

class MockLock:
    def __init__(self):
        self.unlocked = False
        self.events = 0

    def unlock(self):
        self.unlocked = True
        self.events += 1

    def lock(self):
        self.unlocked = False

class RaspberryPiRelayLock:
    def __init__(self, pin, active_high=True, pulse_seconds=3):
        import RPi.GPIO as GPIO
        self.gpio = GPIO
        self.pin = int(pin)
        self.active_high = bool(active_high)
        self.pulse_seconds = float(pulse_seconds)
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.pin, GPIO.OUT)
        self.lock()

    def _write(self, active):
        level = self.gpio.HIGH if (active == self.active_high) else self.gpio.LOW
        self.gpio.output(self.pin, level)

    def unlock(self):
        self._write(True)
        time.sleep(self.pulse_seconds)
        self._write(False)

    def lock(self):
        self._write(False)

    def close(self):
        self.lock()
        self.gpio.cleanup(self.pin)

def create_lock(config_path="config.yaml"):
    import yaml
    with open(config_path, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    hw = cfg["hardware"]
    if hw.get("backend") != "rpi" or not hw.get("enable_lock_output", False):
        return MockLock()
    return RaspberryPiRelayLock(
        hw["relay_bcm_pin"], hw["relay_active_high"], hw["unlock_pulse_seconds"]
    )
