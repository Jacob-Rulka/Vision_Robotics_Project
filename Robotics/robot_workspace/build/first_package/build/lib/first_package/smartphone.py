import rclpy
from rclpy.node import Node
from std_msgs.msg import String 


class SmartphoneNode(Node):
    def __init__(self):
        super().__init__('smartphone')
        self.subscriber = self.create_subscription(
            msg_type=String,
            topic='robot_news',
            callback=self.callback_robot_news,
            qos_profile=10
        )

    def callback_robot_news(self, message:String):
        self.get_logger().info(message.data)



def main(args=None):
    rclpy.init(args=args)
    node = SmartphoneNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__': main()