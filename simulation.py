import numpy as np


def update_boids(positions: np.ndarray, velocities: np.ndarray) -> None:
    """Update boid positions."""
    positions += velocities