"""
Frontier detection — find free cells that border unknown cells.
"""
import numpy as np
from geometry_msgs.msg import Point

class FrontierDetector:
    def __init__(self, node):
        self.node = node

    def find_frontiers(self, robot_pos: Point):
        """Return a list of candidate frontier dictionaries."""
        grid = self.node.costmap.get_grid()
        if grid is None:
            return []
        # TODO: implement actual logic
        return []
