from rclpy.node import Node # Import class to define a node
import rclpy # Import class to initialize RCL-PY environment 
from robot_interfaces.srv import AddTwoIntegers # Import class that defines data structure

class AddTwoIntegerServerNode(Node): # Define a custom node that inherits from Node class
    def __init__(self): # Constructor to define the node
        super().__init__("add_two_integers") # Invoke parent class constructor to define node name
        self.declare_parameter(name="number", value=2) # Provide default value to set the data-type 
        self.number = self.get_parameter(name="number").value 
        self.service = self.create_service(
            srv_type=AddTwoIntegers, # Specify name of the SRV file that defines data structure
            srv_name="add_two_ints", # Nmae of the SRV file
            callback=self.callback_add_two_integers # Callback function that is invoked 
        ) # Instance method to create a service
        self.get_logger().info("Server has been started") # Log the data to console

    def callback_add_two_integers(self, request:AddTwoIntegers.Request, response:AddTwoIntegers.Response): # Callback function taht accepts request and response
        sum = request.operand_one + request.operand_two # Extract the request data
        response.total = sum # Update the response 
        return response # Return the response 

def main(args=None): # Main function 
    rclpy.init(args=args) # Initialize the environment with CLI arguments
    node = AddTwoIntegerServerNode() # Create an instance of node class
    rclpy.spin(node) # Execute the node 
    rclpy.shutdown() # Shutdown the environment


if __name__ == '__main__': main() # Invoke main function