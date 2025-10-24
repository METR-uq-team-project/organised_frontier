"""
Goal selection and scoring logic for choosing the next frontier.
"""
from geometry_msgs.msg import Point
from .utils_geometry import distance_2d

class GoalSelector:
    def __init__(self, node):
        self.node = node

    def select_best(self, candidates, robot_pos: Point):
        """Pick the best goal based on scoring rules."""
        if not candidates:
            return None
        # TODO: implement scoring based on size, unknown count, distance
        return candidates[0]['goal']
