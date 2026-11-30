from pathlib import Path
import cv2
from cv_bridge import CvBridge
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image


class CameraPublisherNode(Node):
    def __init__(self) -> None:
        super().__init__("camera_publisher_node")

        self.declare_parameter("device_index", 0)
        self.declare_parameter("width", 640)
        self.declare_parameter("height", 480)
        self.declare_parameter("fps", 10.0)
        self.declare_parameter("save_images", True)
        self.declare_parameter("output_dir", "captured_frames")

        device_index = int(self.get_parameter("device_index").value)
        width = int(self.get_parameter("width").value)
        height = int(self.get_parameter("height").value)
        fps = float(self.get_parameter("fps").value)
        self.save_images = bool(self.get_parameter("save_images").value)
        self.output_dir = Path(str(self.get_parameter("output_dir").value))

        if self.save_images:
            self.output_dir.mkdir(parents=True, exist_ok=True)

        self.cap = cv2.VideoCapture(device_index)
        if not self.cap.isOpened():
            raise RuntimeError(f"Could not open camera device {device_index}.")

        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

        self.bridge = CvBridge()
        self.publisher_ = self.create_publisher(Image, "/camera/image_raw", 10)
        self.frame_idx = 0

        period = 1.0 / max(fps, 0.1)
        self.timer = self.create_timer(period, self.timer_callback)
        self.get_logger().info("CameraPublisherNode started, publishing to /camera/image_raw")

    def timer_callback(self) -> None:
        ret, frame = self.cap.read()
        if not ret:
            self.get_logger().warn("Failed to capture frame from camera.")
            return

        if self.save_images:
            out_path = self.output_dir / f"frame_{self.frame_idx:06d}.jpg"
            cv2.imwrite(str(out_path), frame)

        msg = self.bridge.cv2_to_imgmsg(frame, encoding="bgr8")
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = "camera_optical_frame"

        self.publisher_.publish(msg)
        self.frame_idx += 1

    def destroy_node(self) -> bool:
        if hasattr(self, "cap") and self.cap.isOpened():
            self.cap.release()
        return super().destroy_node()


def main(args=None) -> None:
    rclpy.init(args=args)
    node = None
    try:
        node = CameraPublisherNode()
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
