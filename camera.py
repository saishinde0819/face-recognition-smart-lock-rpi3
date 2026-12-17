import cv2

class Camera:
    def __init__(self, index=0, width=640, height=480):
        self.index, self.width, self.height = index, width, height
        self.cap = None

    def open(self):
        self.cap = cv2.VideoCapture(self.index)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
        if not self.cap.isOpened():
            raise RuntimeError(f"Could not open camera index {self.index}")

    def read(self):
        if self.cap is None:
            raise RuntimeError("Camera is not open")
        return self.cap.read()

    def close(self):
        if self.cap is not None:
            self.cap.release()
            self.cap = None
