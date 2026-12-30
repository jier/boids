import numpy as np

class Boid:
    def __init__(self,
        position: np.ndarray,
        velocity: np.ndarray, boid_type:str,
        max_speed: float,
        perception_radius: float,
        exhausted_threshold: float,
        exhausted_speed_mult: float,
        health: float = 100.0,
        stamina: float = 100.0,
        variation: float = 0.15) -> None:

        self.position = position.copy()
        self.velocity = velocity.copy()
        # --- intrinsic state ---
        self.mode = boid_type # "vanilla" or "prey" or "predator"
        self.health = health
        self.stamina = stamina
        self.max_speed = max_speed * np.random.uniform(1 - variation, 1+ variation)
        self.perception_radius = perception_radius * np.random.uniform(1 - variation, 1 + variation)  # per-boid if it varies
        self.is_alive = True
        self.is_chasing = False # set by flock each tick depending on mode
        self.exhausted_threshold = exhausted_threshold
        self.exhausted_speed_mult = exhausted_speed_mult

    @property
    def effective_max_speed(self) -> float:
        if self.mode == "predator" and self.stamina < self.exhausted_threshold:
            return self.max_speed * self.exhausted_speed_mult
        return self.max_speed

    def __repr__(self) -> str:
            return f"Boid(pos={self.position}, vel={self.velocity}, alive={self.is_alive}, mode={self.mode})"
