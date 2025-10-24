"""
Publishes RViz markers for frontiers and goals.
"""
from visualization_msgs.msg import MarkerArray, Marker

class MarkerPublisher:
    def __init__(self, node):
        self.node = node
        self.pub = node.create_publisher(MarkerArray, "frontier_markers", 10)

    def publish_goal_marker(self, goal):
        """Publish a simple goal marker."""
        ma = MarkerArray()
        m = Marker()
        m.header.frame_id = "map"
        m.type = Marker.SPHERE
        m.scale.x = m.scale.y = m.scale.z = 0.2
        m.pose.position = goal
        m.color.a = 1.0
        m.color.r = 0.0; m.color.g = 1.0; m.color.b = 0.0
        ma.markers.append(m)
        self.pub.publish(ma)
