#!/usr/bin/env python3
import rclpy # Importing ROS2 library
from rclpy.node import Node # Import the Node class 

class CustomNode(Node): # Creating a custom-node that inherits from Node class
    def __init__(self): # Constructor defined within custom-node class
        super().__init__("py_test") # Invoke the parent constructor and initialize it with node name
        self.counter = 0
        self.get_logger().info("Logging Data!") # Output data to the terminal
        self.create_timer(timer_period_sec=1.0, # Indicate function will be called every second
                          callback=self.timer_callback) # An user defined callback function that is invoked when timer expires

    def timer_callback(self): # An instance method to add a timer
        self.get_logger().info(f"Data Logger! + {self.counter}") # Output data to the terminal
        self.counter += 1 # Increment counter each time function is called

def main(args=None): # Main function with optional arguments 
    rclpy.init(args=args) # Initialize ROS2 communications by passing in any optional arguments 
    node = CustomNode() # Creating an instance of custom-node
    rclpy.spin(node) # Spin the created node to keep it processing
    rclpy.shutdown() # Stops ROS2 client library by shutting down an active context and invalidating associated nodes

if __name__=='__main__': main() # Invoke function when file is invoked directly 