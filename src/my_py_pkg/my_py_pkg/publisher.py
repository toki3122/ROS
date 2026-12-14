#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class RobotNewsStation(Node):
    def __init__(self):
        super().__init__('robot_news_station')
        self.pub_= self.create_publisher(String, '/robot_news', 10)
        self.timer_=self.create_timer(.5,self.publish_news)
        self.get_logger().info("robot_news_station node has been started")
    def publish_news(self):
        msg=String()
        msg.data="breaking news from "+self.get_name()
        self.pub_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node=RobotNewsStation()
    rclpy.spin(node)
    rclpy.shutdown()