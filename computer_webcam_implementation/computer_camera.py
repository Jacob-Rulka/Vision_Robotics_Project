import argparse
from pathlib import Path
import time
from typing import Any, Optional, Tuple
import cv2

DEFAULT_PROJECT_ROOT = Path(
    "/Users/jacobrulka/Documents/GitHub/Vision_Robotics_Project/computer_webcam_implementation"
)
DEFAULT_OUTPUT_DIR = DEFAULT_PROJECT_ROOT / "captured_frames"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Capture frames from a computer camera without ROS 2."
    )
    parser.add_argument(
        "--device",
        type=int,
        default=0,
        help="Camera device index (default: 0)",
    )
    parser.add_argument(
        "--width",
        type=int,
        default=640,
        help="Capture width in pixels (default: 640)",
    )
    parser.add_argument(
        "--height",
        type=int,
        default=480,
        help="Capture height in pixels (default: 480)",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=0.0,
        help="Optional sleep delay between captures in seconds (default: 0.0)",
    )
    parser.add_argument(
        "--save-frames",
        action="store_true",
        help="Save captured frames as JPEG images",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help="Directory for saved frames when --save-frames is set",
    )
    return parser.parse_args()


def open_camera(device: int, width: int, height: int) -> cv2.VideoCapture:
    cap = cv2.VideoCapture(device)
    if not cap.isOpened():
        raise RuntimeError(f"Could not open camera device {device}.")
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
    return cap


def read_frame(cap: cv2.VideoCapture) -> Tuple[bool, Optional[Any]]:
    return cap.read()


def main() -> None:
    args = parse_args()
    if args.save_frames:
        args.output_dir.mkdir(parents=True, exist_ok=True)

    cap = open_camera(args.device, args.width, args.height)
    frame_idx = 0

    try:
        while True:
            ret, frame = read_frame(cap)
            if not ret or frame is None:
                print("Warning: failed to read frame from camera.")
                time.sleep(0.1)
                continue

            if args.save_frames:
                out_path = args.output_dir / f"frame_{frame_idx:06d}.jpg"
                cv2.imwrite(str(out_path), frame)

            frame_idx += 1
            if args.delay > 0:
                time.sleep(args.delay)
    except KeyboardInterrupt:
        print("\nStopped camera capture.")
    finally:
        cap.release()


if __name__ == "__main__":
    main()
