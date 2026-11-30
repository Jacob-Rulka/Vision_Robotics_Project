from pathlib import Path
import time
import cv2


def main() -> None:
    output_dir = Path("captured_frames")
    output_dir.mkdir(parents=True, exist_ok=True)

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Could not open video capture device 0.")

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    try:
        frame_idx = 0
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Warning: failed to read frame from camera.")
                time.sleep(0.1)
                continue

            filename = output_dir / f"frame_{frame_idx:06d}.jpg"
            cv2.imwrite(str(filename), frame)
            print(f"Saved {filename}")

            frame_idx += 1
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("\nStopped image capture.")
    finally:
        cap.release()


if __name__ == "__main__":
    main()
