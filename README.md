# Face Recognition Smart Lock – Raspberry Pi 3

A Raspberry Pi 3-based smart access-control prototype using a camera, OpenCV face recognition, a Flask dashboard, and an electronic door-lock interface.

> **Prototype and safety notice:** This repository is a configurable starter project. Confirm the exact camera, lock type, relay/driver module, power supply, and GPIO wiring against your assembled hardware. GPIO output is disabled by default. Face recognition alone is not strong authentication and can be fooled by photographs or video. Do not use this prototype as the sole security control for a real home, laboratory, or public building.

## Features

- Camera capture and face detection.
- OpenCV LBPH face recognition using locally enrolled face images.
- User enrollment script.
- Flask dashboard with session-based login.
- Access decision logging.
- Relay/driver abstraction with mock mode by default.
- Configurable lock pulse duration and confidence threshold.
- Unit tests for authorization and lock safety defaults.

## Hardware

| Component | Purpose |
|---|---|
| Raspberry Pi 3 Model B | Main controller |
| USB webcam / Raspberry Pi camera | Face image capture |
| Electronic door lock | Physical locking actuator |
| Suitable relay or lock-driver module | Switches lock power safely |
| Regulated power supply | Powers Pi and lock as specified |
| Optional exit button / door sensor | Safer access and door-state monitoring |

**Electrical note:** Do not power an electronic strike, solenoid, or magnetic lock directly from a Raspberry Pi GPIO. Use a properly rated relay/MOSFET driver and a separate lock supply. Add appropriate flyback protection for inductive loads. Ensure a manual mechanical egress method is available. Lock behavior on power failure must comply with the door's safety requirements.

## Repository structure

```text
face-recognition-smart-lock-rpi3/
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── config.yaml
├── app/
│   ├── __init__.py
│   └── web.py
├── smartlock/
│   ├── __init__.py
│   ├── camera.py
│   ├── recognizer.py
│   ├── access.py
│   ├── actuator.py
│   └── logger.py
├── data/
│   └── known_faces/
│       └── .gitkeep
├── models/
│   └── MODEL_README.md
├── hardware/
│   ├── COMPONENTS.md
│   ├── GPIO_PINMAP.md
│   └── WIRING.md
├── docs/
│   ├── SYSTEM_OVERVIEW.md
│   ├── SECURITY_AND_SAFETY.md
│   └── diagrams/
│       └── architecture.mmd
├── tests/
│   ├── test_access.py
│   └── test_actuator.py
└── scripts/
    ├── enroll_face.py
    └── train_model.py
```

## 1. Install on Raspberry Pi OS

Use a Raspberry Pi OS image compatible with your Pi 3 and Python version.

```bash
sudo apt update
sudo apt install -y python3-venv python3-pip python3-opencv
git clone https://github.com/YOUR_USERNAME/face-recognition-smart-lock-rpi3.git
cd face-recognition-smart-lock-rpi3
python3 -m venv .venv --system-site-packages
source .venv/bin/activate
pip install -r requirements.txt
```

If `cv2.face` is unavailable, install an OpenCV build that includes the contrib/face module, compatible with your Raspberry Pi OS and Python version. Avoid installing conflicting OpenCV wheels over the OS package.

## 2. Configure

Edit `config.yaml`:
- Set the camera index.
- Confirm the BCM relay GPIO pin.
- Keep `hardware.enable_lock_output: false` until wiring and relay polarity are verified.
- Keep `hardware.backend: mock` during software tests.
- Set the Flask secret using an environment variable:

```bash
export FLASK_SECRET_KEY='replace-with-a-long-random-secret'
export DASHBOARD_USERNAME='admin'
export DASHBOARD_PASSWORD='set-a-strong-password'
```

Do not commit credentials, face images, trained models, or access logs to a public GitHub repository.

## 3. Enroll an authorized face

Create a directory named after a non-sensitive local user label, then capture samples:

```bash
python scripts/enroll_face.py --name user_01 --camera 0 --count 20
```

The script stores images in `data/known_faces/user_01/`. Use only images of people who have explicitly agreed to enrollment. Avoid using real names in public demo datasets.

## 4. Train the LBPH model

```bash
python scripts/train_model.py
```

The trained model is written to `models/lbph_faces.yml`. The label mapping is stored in `models/labels.json`.

LBPH is a basic demonstration recognizer and may have poor accuracy under changing lighting, pose, camera quality, and distance. Tune the confidence threshold with separate positive and negative test samples.

## 5. Run the dashboard

```bash
python -m app.web
```

Open the dashboard from a trusted local network at:

```text
http://<raspberry-pi-address>:5000
```

Do not expose the Flask development server directly to the internet. For deployment, use a production WSGI server, HTTPS, firewall rules, and strong authentication.

## 6. Tests

```bash
pytest -q
```

Tests use mock lock outputs and do not operate a physical door lock.

## 7. Safety and security limitations

- Face recognition is probabilistic; false accepts and false rejects are possible.
- LBPH does not provide liveness detection or presentation-attack resistance.
- Do not rely on a camera-only face match for high-security access.
- Add a second factor (PIN, key, card, or supervised approval) for real deployment.
- Provide a safe mechanical exit independent of the Raspberry Pi and network.
- Decide fail-safe/fail-secure behavior with the building's fire and egress requirements.
- The relay output is disabled by default. Verify whether the physical lock is fail-safe or fail-secure and confirm relay polarity before enabling.
- Secure the dashboard with strong credentials and keep it on a trusted network.

## Resume-ready project description

**Face Recognition Smart Lock | Raspberry Pi 3, Python, OpenCV, Flask**

- Developed a Raspberry Pi-based smart access-control prototype using camera-based face recognition.
- Implemented face enrollment and LBPH model training using OpenCV.
- Built a Flask dashboard for access monitoring and authorized-user management.
- Integrated an electronic door-lock control interface with configurable relay output and access-event logging.

Use only features that you physically implemented and tested. Clearly describe any safety, authentication, or liveness features as future enhancements unless they are actually present.

## Suggested GitHub repository description

`Raspberry Pi 3 smart access-control prototype using OpenCV face recognition, Flask dashboard and electronic door-lock interface.`

Suggested topics: `raspberry-pi`, `face-recognition`, `opencv`, `flask`, `smart-lock`, `embedded-systems`, `python`, `access-control`, `iot`.

## License

MIT License. See `LICENSE`.
