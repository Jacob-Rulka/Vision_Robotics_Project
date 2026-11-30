from pathlib import Path
import cv2
from cv_bridge import CvBridge
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from ultralytics import YOLO


class YoloSubscriberNode(Node):
    def __init__(self) -> None:
        super().__init__("yolo_subscriber_node")

        self.declare_parameter("model_path", "weights/best.pt")
        self.declare_parameter("conf_threshold", 0.5)
        self.declare_parameter("imgsz", 640)
        self.declare_parameter("publish_annotated", True)
        self.declare_parameter("show_window", False)

        model_path = Path(str(self.get_parameter("model_path").value))
        self.conf_threshold = float(self.get_parameter("conf_threshold").value)
        self.imgsz = int(self.get_parameter("imgsz").value)
        self.publish_annotated = bool(
            self.get_parameter("publish_annotated").value)
        self.show_window = bool(self.get_parameter("show_window").value)

        if not model_path.exists():
            self.get_logger().warn(
                f"Model '{model_path}' not found locally; falling back to 'yolo11n.pt'."
            )
            weights_arg = "yolo11n.pt"
        else:
            weights_arg = str(model_path)

        self.model = YOLO(weights_arg)
        self.bridge = CvBridge()

        self.subscription = self.create_subscription(
            Image,
            "/camera/image_raw",
            self.image_callback,
            10,
        )
        self.annotated_pub = (
            self.create_publisher(Image, "/yolo/annotated_image", 10)
            if self.publish_annotated
            else None
        )

        self.get_logger().info(
            f"YoloSubscriberNode ready with model='{weights_arg}', conf={self.conf_threshold}"
        )

    def image_callback(self, msg: Image) -> None:
        frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding="bgr8")

        results = self.model.predict(
            source=frame,
            conf=self.conf_threshold,
            imgsz=self.imgsz,
            verbose=False,
        )

        result = results[0]
        detections = []
        if result.boxes is not None and len(result.boxes) > 0:
            names = result.names
            for box in result.boxes:
                cls_id = int(box.cls[0].item())
                conf = float(box.conf[0].item())
                label = names.get(cls_id, str(cls_id))
                detections.append(f"{label} ({conf:.2f})")

        if detections:
            self.get_logger().info("Detections: " + ", ".join(detections))

        annotated_frame = result.plot()

        if self.annotated_pub is not None:
            out_msg = self.bridge.cv2_to_imgmsg(
                annotated_frame, encoding="bgr8")
            out_msg.header = msg.header
            self.annotated_pub.publish(out_msg)

        if self.show_window:
            cv2.imshow("YOLO Detections", annotated_frame)
            cv2.waitKey(1)

    def destroy_node(self) -> bool:
        if self.show_window:
            cv2.destroyAllWindows()
        return super().destroy_node()


def main(args=None) -> None:
    rclpy.init(args=args)
    node = None
    try:
        node = YoloSubscriberNode()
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
