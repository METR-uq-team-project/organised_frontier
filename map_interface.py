"""
Costmap interface: subscribes to Nav2 costmap topics and provides helper accessors.
"""
import numpy as np
from nav2_msgs.msg import Costmap
from rclpy.time import Time

class CostmapInterface:
    def __init__(self, node):
        self.node = node
        self.latest_costmap = None
        self.latest_meta = None
        self.sub = node.create_subscription(Costmap, "/global_costmap/costmap", self.callback, 10)

    def callback(self, msg: Costmap):
        try:
            meta = msg.metadata
            self.latest_meta = meta
            self.latest_costmap = np.array(msg.data, dtype=np.uint8).reshape(meta.size_y, meta.size_x)
            self.node.get_logger().info(f"[Costmap] Updated {meta.size_x}×{meta.size_y}")
        except Exception as e:
            self.node.get_logger().error(f"[Costmap] Failed to process: {e}")

    def get_grid(self):
        return self.latest_costmap

    def get_meta(self):
        return self.latest_meta

    def get_robot_position(self):
        # TODO: use TF lookup
        return None
