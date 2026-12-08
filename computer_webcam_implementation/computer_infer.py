import argparse
from pathlib import Path
import time
import cv2

from computer_camera import DEFAULT_PROJECT_ROOT, open_camera, read_frame
from computer_yolo import ComputerYOLO, DEFAULT_WEIGHTS_PATH

DEFAULT_VIDEO_OUTPUT = (
    DEFAULT_PROJECT_ROOT / "outputs" / "computer_camera_inference.mp4"
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run live YOLO inference from a computer camera."
    )
    parser.add_argument(
        "--weights",
        type=Path,
        default=DEFAULT_WEIGHTS_PATH,
        help="Path to trained best.pt weights",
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
        help="Capture width (default: 640)",
    )
    parser.add_argument(
        "--height",
        type=int,
        default=480,
        help="Capture height (default: 480)",
    )
    parser.add_argument(
        "--conf",
        type=float,
        default=0.25,
        help="Confidence threshold (default: 0.25)",
    )
    parser.add_argument(
        "--imgsz",
        type=int,
        default=640,
        help="Inference image size (default: 640)",
    )
    parser.add_argument(
        "--save",
        action="store_true",
        help="Save annotated output video",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_VIDEO_OUTPUT,
        help="Output video path when --save is set",
    )
    parser.add_argument(
        "--no-display",
        action="store_true",
        help="Disable cv2.imshow (recommended for headless Docker)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    detector = ComputerYOLO(
        weights_path=args.weights,
        conf_threshold=args.conf,
        imgsz=args.imgsz,
    )
    cap = open_camera(args.device, args.width, args.height)

    writer = None
    if args.save:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        fps = cap.get(cv2.CAP_PROP_FPS)
        if not fps or fps <= 0:
            fps = 20.0
        actual_w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)) or args.width
        actual_h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)) or args.height
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        writer = cv2.VideoWriter(
            str(args.output), fourcc, fps, (actual_w, actual_h))

    print("Running camera inference. Press 'q' in the window or Ctrl+C to stop.")
    try:
        while True:
            ret, frame = read_frame(cap)
            if not ret or frame is None:
                print("Warning: failed to read frame from camera.")
                time.sleep(0.1)
                continue

            detections, annotated = detector.predict_frame(frame)
            if detections:
                print("Detections: " + ", ".join(detections))

            if writer is not None:
                writer.write(annotated)

            if not args.no_display:
                cv2.imshow("Computer YOLO Inference", annotated)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
    except KeyboardInterrupt:
        print("\nStopping camera inference.")
    finally:
        cap.release()
        if writer is not None:
            writer.release()
        if not args.no_display:
            cv2.destroyAllWindows()
        if args.save:
            print(f"Saved annotated video to: {args.output}")


if __name__ == "__main__":
    main()
