"""
Navigation and action client handling for Nav2.
"""
from rclpy.action import ActionClient
from nav2_msgs.action import NavigateToPose

class NavigationController:
    def __init__(self, node):
        self.node = node
        self.nav_client = ActionClient(node, NavigateToPose, "navigate_to_pose")

    def navigate_to(self, goal):
        """Send navigation goal to Nav2."""
        self.node.get_logger().info(f"[Nav] Navigating to ({goal.x:.2f}, {goal.y:.2f})")
        # TODO: create and send NavigateToPose.Goal()
