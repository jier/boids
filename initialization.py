import numpy as np
from flock import Flock
from boid import Boid


def _sample_uniform(count: int, lower_limits: np.ndarray, upper_limits: np.ndarray) -> np.ndarray:
    """Create a new flock of boids within given  ND bounds. With the condition lower and upper limits to be 1D arrays of the same length

    This function returns  an array of shape (2, count) with each column drawn independently from Uniform(lower, upper) per dimension

    """
    width = upper_limits - lower_limits

    return lower_limits[:, np.newaxis] + np.random.rand(lower_limits.shape[0], count) * width[:, np.newaxis]

def create_flock(
        count: int, bounds: np.ndarray,
        position_bounds: np.ndarray,
        velocity_bounds: np.ndarray,
        perception: float,
        separation: float,
        sep_weight: float,
        ali_weight: float,
        coh_weight: float,
        max_speed: float,
        boundary_weight: float,
        boundary_margin: int,
        boid_type: str ="vanilla"):
    """Setup Flock of Boids sampled uniformly"""

    positions = _sample_uniform(count=count,lower_limits=position_bounds[0], upper_limits=position_bounds[1])
    velocities = _sample_uniform(count=count, lower_limits=velocity_bounds[0],
        upper_limits=velocity_bounds[1])
    boids  = [Boid(positions[:, i], velocities[:, i],
        boid_type=boid_type, max_speed=max_speed, perception_radius=perception) for i in range(count)]
    return Flock(boids=boids,
        bounds=bounds,
        sep_weight=sep_weight,
        coh_weight=coh_weight,
        ali_weight=ali_weight,
        perception=perception,
        separation=separation,
        boundary_margin=boundary_margin,
        boundary_weight=boundary_weight
        )
