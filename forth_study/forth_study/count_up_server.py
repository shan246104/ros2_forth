import time
import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from forth_interfaces.action import CountUp
from rclpy.executors import MultiThreadedExecutor

class CountUpServer(Node):
    def __init__(self):
        super().__init__('count_up_server')
        self._action_server=ActionServer(
            self,
            CountUp,
            '/count_up',
            execute_callback=self.execute_callback,
            goal_callback=self.goal_callback,
            cancel_callback=self.cancel_callback
        )
    def goal_callback(self,goal_request):
        if goal_request.target<=0:
            self.get_logger().info('目标必须大于0，拒绝执行')
            return GoalResponse.REJECT
        self.get_logger().info(f'接受目标:{goal_request.target}')
        return GoalResponse.ACCEPT
    def cancel_callback(self,goal_handle):
        self.get_logger().info('收到取消请求')
        return CancelResponse.ACCEPT
    def execute_callback(self,goal_handle):
        target=goal_handle.request.target
        feedback=CountUp.Feedback()
        result=CountUp.Result()
        count=0
        for i in range(1,target+1):
            if goal_handle.is_cancel_requested:
                goal_handle.canceled()
                result.current=count
                return result
            time.sleep(1.0)
            count=i
            feedback.result = count
            goal_handle.publish_feedback(feedback)
            self.get_logger().info(f'当前进度:{count}')
        goal_handle.succeed()
        result.current=count
        return result

def main():
    rclpy.init()
    node=CountUpServer()
    executor=MultiThreadedExecutor()
    executor.add_node(node)
    executor.spin()
    node.destroy_node()
    rclpy.shutdown()