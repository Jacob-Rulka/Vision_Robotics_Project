import rclpy
from rclpy.node import Node 
from robot_interfaces.srv import AddTwoIntegers 


class Server(Node):
    def __init__(self):
        super().__init__("server_node")
        
        self.declare_parameter(name="number", value=10)
        self.declare_parameter(name="timer_period", value=1.0)

        self.number = self.get_parameter(name="number").value 
        self.timer_value = self.get_parameter(name="timer_period").value
        self.counter:int = self.number

        self.timer = self.create_timer(timer_period_sec=self.timer_value, callback=self.timer_callback)
        self.get_logger().warn("Server has started")


    def timer_callback(self):
        self.get_logger().info(f"Logger: {self.counter}")
        self.counter += 1


def main(args=None):
    rclpy.init(args=args)
    node = Server()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__': main()