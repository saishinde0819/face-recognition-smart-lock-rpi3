from pathlib import Path
import json
import cv2

class FaceRecognizer:
    def __init__(self, cascade_path, model_path, labels_path, threshold=65.0):
        if not hasattr(cv2, "face"):
            raise RuntimeError("cv2.face is unavailable. Install an OpenCV contrib build with LBPH support.")
        self.detector = cv2.CascadeClassifier(cascade_path)
        if self.detector.empty():
            raise FileNotFoundError(f"Could not load Haar cascade: {cascade_path}")
        self.model = cv2.face.LBPHFaceRecognizer_create()
        if not Path(model_path).exists() or not Path(labels_path).exists():
            raise FileNotFoundError("Trained model/labels missing. Run scripts/train_model.py first.")
        self.model.read(model_path)
        self.labels = {int(k): v for k, v in json.loads(Path(labels_path).read_text()).items()}
        self.threshold = float(threshold)

    def predict(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.detector.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=5,
                                               minSize=(60, 60))
        results = []
        for (x, y, w, h) in faces:
            face = cv2.resize(gray[y:y+h, x:x+w], (200, 200))
            label_id, confidence = self.model.predict(face)
            label = self.labels.get(int(label_id)) if confidence <= self.threshold else None
            results.append({"label": label, "confidence": float(confidence),
                            "bbox": [int(x), int(y), int(w), int(h)]})
        return results
