import rclpy
from rclpy.node import Node
from custom_msgs.srv import MyTime
from rclpy.executors import ExternalShutdownException

class ArrayServer(Node):
    def __init__(self): 
        super().__init__('array_server')
        self.srv = self.create_service(MyTime, 'server', self.average_of_array)

    def average_of_array(self, request, response):
        array = request.array
        average = int(sum(array) / len(array))
        response.average = average
        return response

def main():
    try:
        with rclpy.init(): 
            array_server = ArrayServer()
            rclpy.spin(array_server)
    except (KeyboardInterrupt, ExternalShutdownException): pass


if __name__ == '__main__':
    main()
