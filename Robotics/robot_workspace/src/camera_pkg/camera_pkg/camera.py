"""ROS2 camera publisher node."""

from pathlib import Path
from typing import List, Optional

import cv2
import numpy as np
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image


def _numpy_to_image_msg(frame: np.ndarray, encoding: str = 'bgr8') -> Image:
    """Convert an OpenCV/NumPy image array to a sensor_msgs Image message."""
    contiguous = np.ascontiguousarray(frame)
    msg = Image()
    msg.height = int(contiguous.shape[0])
    msg.width = int(contiguous.shape[1])
    msg.encoding = encoding
    msg.is_bigendian = 1 if contiguous.dtype.byteorder == '>' else 0
    channels = 1 if contiguous.ndim < 3 else int(contiguous.shape[2])
    msg.step = msg.width * channels * int(contiguous.dtype.itemsize)
    msg.data = contiguous.tobytes()
    return msg


class CameraPublisher(Node):
    """Publish camera frames (or fallback/file sources) to /camera/image_raw."""

    def __init__(self) -> None:
        super().__init__('camera_publisher')

        self.declare_parameter('device_index', 0)
        self.declare_parameter('source', '')
        self.declare_parameter('width', 640)
        self.declare_parameter('height', 480)
        self.declare_parameter('fps', 10.0)
        self.declare_parameter('save_images', False)
        self.declare_parameter('output_directory', 'captured_frames')
        self.declare_parameter('fallback_to_synthetic', True)

        device_index: int = int(self.get_parameter('device_index').value)
        source: str = str(self.get_parameter('source').value).strip()
        self.width: int = int(self.get_parameter('width').value)
        self.height: int = int(self.get_parameter('height').value)
        fps: float = float(self.get_parameter('fps').value)
        self.save_images = bool(self.get_parameter('save_images').value)
        self.output_directory = Path(str(self.get_parameter('output_directory').value))
        fallback_to_synthetic = bool(self.get_parameter('fallback_to_synthetic').value)

        if self.save_images:
            self.output_directory.mkdir(parents=True, exist_ok=True)

        self.video_capture: Optional[cv2.VideoCapture] = None
        self._image_files: List[Path] = []
        self._image_cursor = 0
        self._use_synthetic = False

        self._init_source(device_index, source, fallback_to_synthetic)

        self.publisher = self.create_publisher(Image, '/camera/image_raw', 10)
        self.frame_index = 0

        period = 1.0 / max(fps, 0.1)
        self.timer = self.create_timer(period, self.timer_callback)
        self.get_logger().info('CameraPublisher started, publishing to /camera/image_raw')

    def _init_source(
        self,
        device_index: int,
        source: str,
        fallback_to_synthetic: bool,
    ) -> None:
        """Initialize camera device, file/directory source, or synthetic fallback."""
        if source.lower() == 'synthetic':
            self._use_synthetic = True
            self.get_logger().info('Using synthetic test pattern source')
            return

        if source:
            source_path = Path(source)
            if source_path.is_dir():
                exts = {'.jpg', '.jpeg', '.png', '.bmp'}
                self._image_files = sorted(
                    p for p in source_path.iterdir() if p.is_file() and p.suffix.lower() in exts
                )
                if not self._image_files:
                    raise RuntimeError(f'No image files found in directory: {source}')
                self.get_logger().info(
                    f'Streaming {len(self._image_files)} images from {source_path}'
                )
                return

            cap = cv2.VideoCapture(source)
            if not cap.isOpened():
                raise RuntimeError(f'Could not open video/image source: {source}')
            self.video_capture = cap
            return

        cap = cv2.VideoCapture(device_index)
        if cap.isOpened():
            cap.set(propId=cv2.CAP_PROP_FRAME_WIDTH, value=self.width)
            cap.set(propId=cv2.CAP_PROP_FRAME_HEIGHT, value=self.height)
            self.video_capture = cap
            return

        cap.release()
        if fallback_to_synthetic:
            self._use_synthetic = True
            self.get_logger().warn(
                f'Could not open camera device {device_index}; '
                'falling back to synthetic test frames'
            )
            return

        raise RuntimeError(f'Could not open camera device {device_index}')

    def _read_frame(self) -> Optional[np.ndarray]:
        """Read the next frame from the configured source."""
        if self._use_synthetic:
            frame = np.zeros((self.height, self.width, 3), dtype=np.uint8)
            frame[:, :] = (30, 40, 50)
            x = (self.frame_index * 15) % max(self.width - 80, 1)
            cv2.rectangle(frame, (x, 60), (x + 80, 140), (0, 200, 255), -1)
            cv2.putText(
                frame,
                f'Synthetic Frame {self.frame_index}',
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 255),
                2,
            )
            return frame

        if self._image_files:
            image_path = self._image_files[self._image_cursor]
            self._image_cursor = (self._image_cursor + 1) % len(self._image_files)
            frame = cv2.imread(str(image_path))
            if frame is None:
                self.get_logger().warn(f'Failed to read image: {image_path}')
            return frame

        if self.video_capture is None:
            return None

        ret, frame = self.video_capture.read()
        if not ret:
            # Rewind video files when reaching the end
            if self.video_capture.get(cv2.CAP_PROP_FRAME_COUNT) > 0:
                self.video_capture.set(cv2.CAP_PROP_POS_FRAMES, 0)
                ret, frame = self.video_capture.read()
            if not ret:
                return None
        return frame

    def timer_callback(self) -> None:
        """Capture a frame and publish it as sensor_msgs/Image."""
        frame = self._read_frame()
        if frame is None:
            self.get_logger().warn('Failed to capture from camera')
            return

        if self.save_images:
            output_path = self.output_directory / f'frame_{self.frame_index:06d}.jpg'
            cv2.imwrite(str(output_path), frame)

        message = _numpy_to_image_msg(frame, encoding='bgr8')
        message.header.stamp = self.get_clock().now().to_msg()
        message.header.frame_id = 'camera_optical_frame'

        self.publisher.publish(message)
        self.frame_index += 1

    def destroy_node(self) -> bool:
        """Release camera resources before shutting down."""
        if self.video_capture is not None and self.video_capture.isOpened():
            self.video_capture.release()
        return super().destroy_node()


def main(args=None) -> None:
    """Entry point for the camera publisher node."""
    rclpy.init(args=args)
    node = None
    try:
        node = CameraPublisher()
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
