"""
Centerline nudging — builds medial-axis distance transform from costmap.
"""
import math, cv2, numpy as np
from dataclasses import dataclass

@dataclass
class CenterlineParams:
    force: bool = True
    min_grad_px: float = 0.01
    max_steps: int = 400
    search_window_px: int = 12
    unknown_is_blocked: bool = True
    safety_margin_m: float = 0.05
    occupied_threshold: int = 70

class CenterlineNudger:
    def __init__(self, params: CenterlineParams):
        self.params = params
        self._dist = None
        self._free_mask = None
        self.map_info = None

    def update_from_costmap(self, meta, grid_u8: np.ndarray, robot_radius_m: float):
        """Compute free-space distance transform."""
        pass  # TODO: copy implementation from your existing file

    def nudge_to_center(self, goal_xy):
        """Return a slightly 'centered' version of the goal."""
        return goal_xy
