#!/usr/bin/env python3
"""
Main ROS2 node entrypoint for Robust Frontier Explorer.
Wires together costmap interface, frontier detection, goal selection, and navigation.
"""

import rclpy
from rclpy.node import Node

# --- Local imports ---
from .centerline import CenterlineNudger, CenterlineParams
from .map_interface import CostmapInterface
from .frontier_detection import FrontierDetector
from .goal_selection import GoalSelector
from .navigation_control import NavigationController
from .markers_viz import MarkerPublisher
from .utils_geometry import distance_2d

class RobustFrontierExplorer(Node):
    """High-level ROS2 node orchestrating frontier exploration."""

    def __init__(self):
        super().__init__("robust_frontier_explorer")

        # --- Core subsystems ---
        self.costmap = CostmapInterface(self)
        self.frontiers = FrontierDetector(self)
        self.goals = GoalSelector(self)
        self.navigator = NavigationController(self)
        self.markers = MarkerPublisher(self)
        self.centerline = CenterlineNudger(params=CenterlineParams())

        self.timer = self.create_timer(1.0, self.exploration_cycle)
        self.get_logger().info("[Init] RobustFrontierExplorer ready.")

    def exploration_cycle(self):
        """Main periodic logic (called by timer)."""
        robot = self.costmap.get_robot_position()
        if robot is None:
            return

        candidates = self.frontiers.find_frontiers(robot)
        if not candidates:
            self.get_logger().info("No frontiers found.")
            return

        goal = self.goals.select_best(candidates, robot)
        if goal:
            self.navigator.navigate_to(goal)
            self.markers.publish_goal_marker(goal)

def main(args=None):
    rclpy.init(args=args)
    node = RobustFrontierExplorer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
