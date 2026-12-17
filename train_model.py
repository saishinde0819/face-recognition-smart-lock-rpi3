from pathlib import Path
import json
import cv2
import numpy as np

def main():
    if not hasattr(cv2, "face"):
        raise SystemExit("cv2.face missing. Install OpenCV contrib with LBPH support.")
    root = Path("data/known_faces")
    images, labels = [], []
    label_map = {}
    for label_id, person_dir in enumerate(sorted(p for p in root.iterdir() if p.is_dir())):
        label_map[label_id] = person_dir.name
        for image_path in sorted(person_dir.glob("*")):
            image = cv2.imread(str(image_path), cv2.IMREAD_GRAYSCALE)
            if image is None:
                continue
            images.append(cv2.resize(image, (200, 200)))
            labels.append(label_id)
    if not images:
        raise SystemExit("No enrollment images found in data/known_faces/")
    model = cv2.face.LBPHFaceRecognizer_create()
    model.train(images, np.array(labels, dtype=np.int32))
    Path("models").mkdir(exist_ok=True)
    model.write("models/lbph_faces.yml")
    Path("models/labels.json").write_text(json.dumps(label_map, indent=2))
    print(f"Trained with {len(images)} images and {len(label_map)} labels")

if __name__ == "__main__":
    main()
