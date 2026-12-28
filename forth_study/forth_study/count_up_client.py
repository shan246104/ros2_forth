import sys
import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node
from action_msgs.msg import GoalStatus
from forth_interfaces.action import CountUp

class CountUpClient(Node):
    def __init__(self):
        super().__init__('count_up_client')
        self._client=ActionClient(self,CountUp,'/count_up')
        self._goal_handle=None
        self.feedback_count=0
        self.cancel_after=0
        self.done=False

    def send_goal(self,target,cancel_after=0):
        self.cancel_after=cancel_after
        self._client.wait_for_server()
        goal=CountUp.Goal()
        goal.target=target
        self._send_goal_future=self._client.send_goal_async(
            goal,feedback_callback=self.feedback_callback)
        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self,future):
        goal_handle=future.result()
        self._goal_handle=goal_handle
        if not goal_handle.accepted:
            self.get_logger().info('目标被拒绝：目标必须大于0')
            self.done=True
            return
        self.get_logger().info('目标已被接受')
        self._get_result_future=goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.result_callback)

    def feedback_callback(self,feedback_msg):
        feedback=feedback_msg.feedback
        self.feedback_count += 1
        self.get_logger().info(f'收到反馈:当前数到{feedback.result}')
        if self.cancel_after and self.feedback_count==self.cancel_after:
            self.get_logger().info('收到第3次反馈，发起取消')
            self._cancel_future=self._goal_handle.cancel_goal_async()

    def result_callback(self, future):
        result=future.result()
        status=result.status
        value=result.result.current
        if status==GoalStatus.STATUS_CANCELED:
            self.get_logger().info(f'CANCELED，实际计数到{value}')
        elif status==GoalStatus.STATUS_SUCCEEDED:
            self.get_logger().info(f'执行成功，最终结果{value}')
        else:
            self.get_logger().info(f'执行失败，状态{status}')
        self.done=True

def main():
    rclpy.init()
    node=CountUpClient()
    target=int(sys.argv[1])
    cancel_after=3 if len(sys.argv)>2 and sys.argv[2]=='cancel'else 0
    node.send_goal(target,cancel_after)
    while rclpy.ok() and not node.done:
        rclpy.spin_once(node,timeout_sec=0.1)
    node.destroy_node()
    rclpy.shutdown()