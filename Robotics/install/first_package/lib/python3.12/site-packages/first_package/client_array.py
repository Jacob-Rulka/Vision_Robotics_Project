from custom_msgs.srv import MyTime
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

class ArrayClient(Node):
    def __init__(self):
        super().__init__('array_client')
        self.cli = self.create_client(MyTime, 'server')
        while not self.cli.wait_for_service(timeout_sec=1.0): self.get_logger().info('service not available, waiting again...')
        self.request = MyTime.Request()

    def send_request(self, array):
        self.request.array = array
        print(f"Sending {self.request.array}")
        return self.cli.call_async(self.request)

def main(args=None):
    try:
        with rclpy.init(args=args):
            array_client = ArrayClient()
            future = array_client.send_request([10, 0, 5, -20, 13, 7, -9, -6])
            rclpy.spin_until_future_complete(array_client, future)
            response = future.result()
            print(response)
            array_client.get_logger().info(
                'Array input: %s  Average: %d' %
                (array_client.request.array, response.average))
    except (KeyboardInterrupt, ExternalShutdownException): pass
1
