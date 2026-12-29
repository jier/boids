import numpy as np
from config import VARIATION


class Boid:
    def __init__(self, position: np.ndarray, velocity: np.ndarray, boid_type:str, max_speed: float, perception_radius: float) -> None:
        self.position = position.copy()
        self.velocity = velocity.copy()
        # --- intrinsic state ---
        self.mode = boid_type # "vanilla" or "prey" or "predator"
        self.health = 100.0
        self.stamina = 100.0
        self.max_speed = max_speed * np.random.uniform(1 - VARIATION, 1+ VARIATION)
        self.perception_radius = perception_radius * np.random.uniform(1 - VARIATION, 1 + VARIATION)  # per-boid if it varies

    def __repr__(self) -> str:
            return f"Boid(pos={self.position}, vel={self.velocity})"
