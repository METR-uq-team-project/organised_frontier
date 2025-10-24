"""
Small math and coordinate utilities.
"""
import math
from geometry_msgs.msg import Point

def distance_2d(a: Point, b: Point) -> float:
    """Compute Euclidean distance in XY plane."""
    return math.hypot(a.x - b.x, a.y - b.y)

def world_to_grid(x, y, meta):
    """Convert world coords to grid index (placeholder)."""
    return 0, 0

def grid_to_world(gx, gy, meta):
    """Convert grid coords to world coords (placeholder)."""
    return Point(x=0.0, y=0.0)
