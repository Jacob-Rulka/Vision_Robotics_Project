"""ROS2 YOLO object detection subscriber node."""

from pathlib import Path
from typing import Dict, Tuple

from ament_index_python.packages import get_package_share_directory
import cv2
import numpy as np
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from ultralytics import YOLO


_ENCODING_MAP: Dict[str, Tuple[np.dtype, int]] = {
    'bgr8': (np.dtype(np.uint8), 3),
    'rgb8': (np.dtype(np.uint8), 3),
    'bgra8': (np.dtype(np.uint8), 4),
    'rgba8': (np.dtype(np.uint8), 4),
    'mono8': (np.dtype(np.uint8), 1),
    '8UC1': (np.dtype(np.uint8), 1),
    '8UC3': (np.dtype(np.uint8), 3),
    '8UC4': (np.dtype(np.uint8), 4),
}


def _image_msg_to_bgr(msg: Image) -> np.ndarray:
    """Decode a sensor_msgs/Image message into a BGR OpenCV array."""
    if msg.encoding not in _ENCODING_MAP:
        raise ValueError(f'Unsupported image encoding: {msg.encoding}')

    dtype, channels = _ENCODING_MAP[msg.encoding]
    if msg.is_bigendian:
        dtype = dtype.newbyteorder('>')

    row_bytes = msg.width * channels * dtype.itemsize
    buf = np.frombuffer(msg.data, dtype=np.uint8)
    rows = buf.reshape((msg.height, msg.step))
    raw = rows[:, :row_bytes].view(dtype=dtype)

    if channels == 1:
        frame = raw.reshape((msg.height, msg.width)).copy()
        return cv2.cvtColor(frame, cv2.COLOR_GRAY2BGR)

    frame = raw.reshape((msg.height, msg.width, channels)).copy()
    if msg.encoding == 'rgb8':
        return cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
    if msg.encoding == 'rgba8':
        return cv2.cvtColor(frame, cv2.COLOR_RGBA2BGR)
    if msg.encoding == 'bgra8':
        return cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)
    return frame


def _bgr_to_image_msg(frame: np.ndarray) -> Image:
    """Convert a BGR OpenCV array to a sensor_msgs/Image message."""
    contiguous = np.ascontiguousarray(frame, dtype=np.uint8)
    msg = Image()
    msg.height = int(contiguous.shape[0])
    msg.width = int(contiguous.shape[1])
    msg.encoding = 'bgr8'
    msg.is_bigendian = 0
    msg.step = msg.width * 3
    msg.data = contiguous.tobytes()
    return msg


def _resolve_fallback_weights(share_dir: Path) -> str:
    """Find an available local YOLO weight file before falling back to hub download."""
    candidates = [
        share_dir / 'weights' / 'yolo26n.pt',
        share_dir / 'weights' / 'yolo11n.pt',
    ]
    for base in (Path.cwd(), Path(__file__).resolve()):
        for parent in (base, *base.parents):
            candidates.append(parent / 'yolo26n.pt')
            candidates.append(parent / 'yolo11n.pt')

    for candidate in candidates:
        if candidate.is_file():
            return str(candidate)

    return 'yolo11n.pt'


class YoloSubscriber(Node):
    """Run YOLO object detection on /camera/image_raw and publish annotated frames."""

    def __init__(self) -> None:
        super().__init__('yolo_subscriber_node')
        share_dir = Path(get_package_share_directory('perception_pkg'))
        default_weights = str(share_dir / 'weights' / 'best.pt')

        self.declare_parameter('model_path', default_weights)
        self.declare_parameter('confidence_threshold', 0.5)
        self.declare_parameter('imgsz', 640)
        self.declare_parameter('publish_annotated', True)
        self.declare_parameter('show_window', False)

        model_path = Path(str(self.get_parameter('model_path').value))
        self.confidence_threshold = float(self.get_parameter('confidence_threshold').value)
        self.imgsz = int(self.get_parameter('imgsz').value)
        self.publish_annotated = bool(self.get_parameter('publish_annotated').value)
        self.show_window = bool(self.get_parameter('show_window').value)
        self._window_opened = False

        if not model_path.exists():
            weight_arguments = _resolve_fallback_weights(share_dir)
            self.get_logger().warn(
                f"Model '{model_path}' not found; falling back to '{weight_arguments}'"
            )
        else:
            weight_arguments = str(model_path)

        self.model = YOLO(weight_arguments)

        self.subscription = self.create_subscription(
            Image, '/camera/image_raw', self.image_callback, 10
        )
        self.annotated_publisher = (
            self.create_publisher(Image, '/yolo/annotated_image', 10)
            if self.publish_annotated
            else None
        )

        self.get_logger().info(
            f"Yolo Subscriber ready with model = '{weight_arguments}', "
            f'confidence = {self.confidence_threshold}'
        )

    def image_callback(self, msg: Image) -> None:
        """Run YOLO inference on incoming images and publish detections."""
        frame = _image_msg_to_bgr(msg)
        results = self.model.predict(
            source=frame,
            conf=self.confidence_threshold,
            imgsz=self.imgsz,
            verbose=False,
        )

        result = results[0]
        detections = []

        if result.boxes is not None and len(result.boxes) > 0:
            names = result.names
            for box in result.boxes:
                cls_id = int(box.cls[0].item())
                confidence = float(box.conf[0].item())
                label = names.get(cls_id, str(cls_id))
                detections.append(f'{label} {confidence:.2f}')

        if detections:
            self.get_logger().info('Detections: ' + ', '.join(detections))

        annotated_frame = result.plot()

        if self.annotated_publisher is not None:
            output_message = _bgr_to_image_msg(annotated_frame)
            output_message.header = msg.header
            self.annotated_publisher.publish(output_message)

        if self.show_window:
            try:
                cv2.imshow('YOLO Detections', annotated_frame)
                cv2.waitKey(1)
                self._window_opened = True
            except cv2.error as exc:
                self.get_logger().warn(f'Disabling show_window due to OpenCV GUI error: {exc}')
                self.show_window = False

    def destroy_node(self) -> bool:
        """Clean up OpenCV windows on shutdown."""
        if self._window_opened:
            cv2.destroyAllWindows()
        return super().destroy_node()


def main(args=None) -> None:
    """Entry point for the YOLO subscriber node."""
    rclpy.init(args=args)
    node = None
    try:
        node = YoloSubscriber()
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
