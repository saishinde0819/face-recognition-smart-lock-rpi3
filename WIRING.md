# Wiring and lock safety

- Raspberry Pi GPIO -> relay module input only, provided its logic requirements
  are compatible with 3.3V GPIO.
- Relay contact / MOSFET output -> electronic lock supply circuit, according
  to the lock and driver datasheets.
- Use a separate lock power supply with adequate current capacity.
- Add a fuse and suitable transient suppression for inductive loads.
- Never power the lock from the Raspberry Pi 5V pin.
- Verify relay active polarity with a multimeter and dummy load before attaching
  the real lock.
- Provide an independent mechanical/manual egress method.
- Confirm whether the lock is fail-safe or fail-secure and ensure fire/egress
  compliance. A software project must not compromise emergency exit.
