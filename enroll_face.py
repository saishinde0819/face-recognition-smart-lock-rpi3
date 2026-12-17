import argparse
from pathlib import Path
import cv2

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", required=True, help="Use a non-identifying label such as user_01")
    parser.add_argument("--camera", type=int, default=0)
    parser.add_argument("--count", type=int, default=20)
    args = parser.parse_args()

    cascade_path = "/usr/share/opencv4/haarcascades/haarcascade_frontalface_default.xml"
    cascade = cv2.CascadeClassifier(cascade_path)
    if cascade.empty():
        raise SystemExit(f"Could not load Haar cascade: {cascade_path}")

    out = Path("data/known_faces") / args.name
    out.mkdir(parents=True, exist_ok=True)
    cap = cv2.VideoCapture(args.camera)
    if not cap.isOpened():
        raise SystemExit("Could not open camera")

    saved = 0
    print("Look at the camera and move slightly between captures. Press q to quit.")
    try:
        while saved < args.count:
            ok, frame = cap.read()
            if not ok:
                continue
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = cascade.detectMultiScale(gray, 1.2, 5, minSize=(60, 60))
            for (x, y, w, h) in faces[:1]:
                face = cv2.resize(gray[y:y+h, x:x+w], (200, 200))
                path = out / f"face_{saved:03d}.png"
                cv2.imwrite(str(path), face)
                saved += 1
                print(f"Saved {path} ({saved}/{args.count})")
                break
            cv2.imshow("Enrollment - press q to quit", frame)
            if cv2.waitKey(250) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()
    print(f"Enrollment complete: {saved} images")

if __name__ == "__main__":
    main()
