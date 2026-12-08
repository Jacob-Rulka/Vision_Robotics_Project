from rclpy.node import Node
import rclpy 
from robot_interfaces.msg import HardwareStatus


class HardwareStatusNode(Node):
    def __init__(self):
        super().__init__('hardware_status')
        self.publisher = self.create_publisher(
            msg_type=HardwareStatus,
            topic="hardware_status",
            qos_profile=10
        )
        self.timer = self.create_timer(timer_period_sec=1.0, callback=self.publish_status)
        self.get_logger().info("HW status has been started!")

    def publish_status(self):
        msg = HardwareStatus()
        msg.temperature = 43.7
        msg.are_motors_ready = True
        msg.debug_message = "Nothing Special"
        self.publisher.publish(msg=msg)


def main(args=None):
    rclpy.init(args=args)
    node = HardwareStatusNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__': main()