"""ROS2 node to save incoming camera frames to disk."""

from pathlib import Path
import re
from typing import Dict, Tuple

import cv2
import numpy as np
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image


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

_FRAME_RE = re.compile(r'^frame_(\d+)\.jpg$')


def _next_frame_index(output_dir: Path) -> int:
    """Return the next unused frame index in output_dir."""
    max_idx = -1
    for entry in output_dir.iterdir():
        if entry.is_file():
            match = _FRAME_RE.match(entry.name)
            if match:
                max_idx = max(max_idx, int(match.group(1)))
    return max_idx + 1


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


class ImageSaver(Node):
    """Subscribe to an image topic and save frames to an output directory."""

    def __init__(self) -> None:
        super().__init__('image_saver')

        self.declare_parameter('topic', '/camera/image_raw')
        self.declare_parameter('output_directory', 'captured_frames')

        topic = str(self.get_parameter('topic').value)
        self.output_directory = Path(str(self.get_parameter('output_directory').value))
        self.output_directory.mkdir(parents=True, exist_ok=True)

        self.frame_index = _next_frame_index(self.output_directory)
        self.subscription = self.create_subscription(Image, topic, self.image_callback, 10)
        self.get_logger().info(f'Saving images from {topic} to {self.output_directory}')

    def image_callback(self, msg: Image) -> None:
        """Save each received image frame as a JPEG file."""
        frame = _image_msg_to_bgr(msg)
        output_path = self.output_directory / f'frame_{self.frame_index:06d}.jpg'
        if not cv2.imwrite(str(output_path), frame):
            self.get_logger().warn(f'Failed to write image: {output_path}')
            return
        self.frame_index += 1


def main(args=None) -> None:
    """Entry point for the image saver node."""
    rclpy.init(args=args)
    node = None
    try:
        node = ImageSaver()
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
