# System overview

1. Camera captures a frame.
2. Haar cascade detects face regions.
3. LBPH recognizer compares detected face regions with locally enrolled labels.
4. Access logic evaluates whether the predicted label is in the authorized set.
5. The lock interface issues a short unlock pulse only when configured and enabled.
6. Flask dashboard provides a local authenticated manual unlock request.
7. Access events are appended to a local JSONL log.

The starter code provides recognition and dashboard building blocks. The
camera-to-actuator loop must be integrated and validated for the exact installed
camera and lock hardware before claiming an end-to-end deployed system.
