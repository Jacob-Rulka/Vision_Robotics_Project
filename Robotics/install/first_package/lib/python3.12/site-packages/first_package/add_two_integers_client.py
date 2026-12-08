import rclpy # Import class to initialize RCL-PY environment 
from rclpy.node import Node # # Import class to define a node
from robot_interfaces.srv import AddTwoIntegers #  Import class that defines data structure
from functools import partial # Import an utility tool to pass extra arguments into callback functions

class Client(Node): # Create a custom client that inherits from Node class
    def __init__(self): # Constructor function
        super().__init__('add_two_ints_client') # Initialize the underlying node with unique name
        self.client = self.create_client(
            srv_type=AddTwoIntegers, # Specify the service type
            srv_name='add_two_ints' # Specify the service name
        ) # An instance method that creates a service client 

    def callback_function(self, operand_one, operand_two): # Define a call-back function where request can be sent 
        while not self.client.wait_for_service(timeout_sec=1.0): # Blocks execution until matching server is up and running
            self.get_logger().warn("Waiting for server...") # Log the warning to console
        
        request = AddTwoIntegers.Request() # Create a request instance based on the SRV file
        request.operand_one = operand_one # Update the request parameters
        request.operand_two = operand_two # Update the request parameters

        future = self.client.call_async(request) # Send the request to server asynchronously 
        future.add_done_callback(
            partial(self.callback, request=request) # Function to bundle the orginal request object into the callback
        ) # Registers a function to be executed automatically once the server finishes processing and returns a future result 

    def callback(self, future, request): # Function accepts future object and request 
        response = future.result() # Extract the actual response object once the server has responded 
        self.get_logger().info(f"{str(request.operand_one)} + {str(request.operand_two)} = {str(response.total)}") # Log the data to console

def main(args=None): # Main function that accepts CLI arguments
    rclpy.init(args=args) # Initialize the ROS2 environment
    node = Client() # Instantiate the custom client node 
    node.callback_function(10, 20) # Invoke function to trigger the service request right after startup 
    rclpy.spin(node) # Keep the node alive and processing
    rclpy.shutdown() # Shutdown the node 
 
if __name__ == '__main__': main() # Invoke main function