import rclpy
from rclpy.node import Node
from my_msgs.msg import NumPair

class SubscriberNode(Node):
    def __init__(self):
        super().__init__('subscriber_node_aa')
        self.subscription=self.create_subscription(NumPair,'num_pair',self.listener_callback,10)
    def listener_callback(self,msg):
        total=msg.num1+msg.num2
        self.get_logger().info(f'收到{msg.num1}+{msg.num2}={total}')

def main():
    rclpy.init()
    node=SubscriberNode()
    rclpy.spin(node)
    rclpy.shutdown()