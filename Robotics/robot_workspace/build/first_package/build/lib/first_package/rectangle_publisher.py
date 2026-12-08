import rclpy
from rclpy.node import Node
from robot_interfaces.srv import ComputeRectangleArea

class RectangleStatusPublisher(Node):
    def __init__(self):
        super().__init__("area_publisher")
        self.publisher = self.create_publisher(msg_type=ComputeRectangleArea, topic='area_calculator', qos_profile=10)
        self.timer = self.create_timer(timer_period_sec=1.0, callback=self.publish_area)

    def publish_area(self):
        msg = ComputeRectangleArea()
        msg.length = 10
        msg.width = 20
        msg.area = 10* 20
        self.publisher.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = RectangleStatusPublisher()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__': main()