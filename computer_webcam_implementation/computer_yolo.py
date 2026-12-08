import argparse
from pathlib import Path
from typing import Any, List, Tuple
import cv2
from ultralytics import YOLO

DEFAULT_PROJECT_ROOT = Path(
    "/Users/jacobrulka/Documents/GitHub/Vision_Robotics_Project/computer_webcam_implementation"
)
DEFAULT_WEIGHTS_PATH = Path(
    "/Users/jacobrulka/Documents/GitHub/Vision_Robotics_Project/Project_Step_3_prepare_the_data/runs/yolo26n_final_project/weights/best.pt"
)
DEFAULT_IMAGE_OUTPUT = DEFAULT_PROJECT_ROOT / "outputs" / "annotated_result.jpg"


class ComputerYOLO:
    def __init__(
        self,
        weights_path: Path = DEFAULT_WEIGHTS_PATH,
        conf_threshold: float = 0.25,
        imgsz: int = 640,
    ) -> None:
        if not weights_path.exists():
            raise FileNotFoundError(
                f"Trained weights not found: {weights_path}")

        self.weights_path = weights_path
        self.conf_threshold = conf_threshold
        self.imgsz = imgsz
        self.model = YOLO(str(weights_path))

    def predict_frame(self, frame: Any) -> Tuple[List[str], Any]:
        results = self.model.predict(
            source=frame,
            conf=self.conf_threshold,
            imgsz=self.imgsz,
            verbose=False,
        )
        result = results[0]

        detections: List[str] = []
        if result.boxes is not None and len(result.boxes) > 0:
            names = result.names
            for box in result.boxes:
                cls_id = int(box.cls[0].item())
                conf = float(box.conf[0].item())
                label = names.get(cls_id, str(cls_id))
                detections.append(f"{label} ({conf:.2f})")

        annotated_frame = result.plot()
        return detections, annotated_frame


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run YOLO inference on an image file using best.pt."
    )
    parser.add_argument(
        "--weights",
        type=Path,
        default=DEFAULT_WEIGHTS_PATH,
        help="Path to best.pt weights",
    )
    parser.add_argument(
        "--source",
        type=Path,
        required=True,
        help="Path to an input image file",
    )
    parser.add_argument(
        "--conf",
        type=float,
        default=0.5,
        help="Confidence threshold (default: 0.5)",
    )
    parser.add_argument(
        "--imgsz",
        type=int,
        default=640,
        help="Inference image size (default: 640)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_IMAGE_OUTPUT,
        help="Output path for annotated image",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if not args.source.exists():
        raise FileNotFoundError(f"Input source not found: {args.source}")

    detector = ComputerYOLO(
        weights_path=args.weights,
        conf_threshold=args.conf,
        imgsz=args.imgsz,
    )
    frame = cv2.imread(str(args.source))
    if frame is None:
        raise RuntimeError(f"Could not read image from: {args.source}")

    detections, annotated = detector.predict_frame(frame)
    if detections:
        print("Detections: " + ", ".join(detections))
    else:
        print("No detections above threshold.")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(args.output), annotated)
    print(f"Saved annotated image to: {args.output}")


if __name__ == "__main__":
    main()
