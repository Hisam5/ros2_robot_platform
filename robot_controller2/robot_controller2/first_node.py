#!/usr/bin/env python3  
import rclpy
from rclpy.node import Node

class MyNode(Node):
    def __init__(self):
        super().__init__("first_node")
        #self.get_logger().info("ROS") 
        self.timer_callback()
        self.create_timer(0.1,self.timer_callback)

    def timer_callback(self):
        self.get_logger().info("HI there")
        

        #We've used the colcon build --symlink-install for 
        #auto refreshing so we dont have to colcon build and source ~/.bachrc each time we 
        #an edit on the node
    

def main(args=None):
    rclpy.init(args=args)
    node = MyNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()