import rclpy
from rclpy.node import Node
from my_msgs.msg import NumPair

class PublisherNode(Node):
    def __init__(self):
        super().__init__('publisher_node_aa')
        self.publisher=self.create_publisher(NumPair, 'num_pair', 10)
        self.timer=self.create_timer(1.0,self.timer_callback)
    def timer_callback(self):
        msg=NumPair()
        msg.num1=10
        msg.num2=20
        self.publisher.publish(msg)
        self.get_logger().info(f'发布:{msg.num1}+{msg.num2}')

def main():
    rclpy.init()
    node=PublisherNode()
    rclpy.spin(node)
    rclpy.shutdown()
