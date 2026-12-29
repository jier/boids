import numpy as np


def new_flock(count: int, lower_limits: np.ndarray, upper_limits: np.ndarray) -> np.ndarray:
    """Create a new flock of boids within given bounds."""
    width = upper_limits - lower_limits
    return lower_limits[:, np.newaxis] + np.random.rand(2, count) * width[:, np.newaxis]