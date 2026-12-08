from rclpy.node import Node
import rclpy 
from std_msgs.msg import String 

class RobotNewsStation(Node):
    def __init__(self): 
        super().__init__('robot_news_station')
        self.publisher = self.create_publisher(msg_type=String, # Data-Type of the topic
                                               topic='robot_news', # Name of topic
                                               qos_profile=10 # Buffer of up to 10 messages to send
                                            )
        self.timeer = self.create_timer(timer_period_sec=1, callback=self.publish_news)
        self.get_logger().info("Robot News Station has been started!")

    def publish_news(self):
        message = String()
        message.data = "Hello"
        self.publisher.publish(msg=message)

    
def main(args=None):
    rclpy.init(args=args)
    node = RobotNewsStation()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__': main()