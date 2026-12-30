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
        count: int,
        bounds: np.ndarray,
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
        composition: dict[str, int] | None,
        speed_mults: dict[str, float] | None,
        flee_weight:float,
        chase_weight: float,
        variation: float,
        catch_radius:float,
        prey_health_drain: float,
        predator_stamina_drain: float,
        predator_stamina_regen: float,
        exhausted_threshold:float,
        exhausted_speed_mult:float
        ):
    """Setup Flock of Boids sampled uniformly"""

    if composition is None:
        composition = {"vanilla": count}

    assert sum(composition.values()) == count, "The composition cannot be more than the number of boid counts"

    positions = _sample_uniform(count=count,lower_limits=position_bounds[0], upper_limits=position_bounds[1])
    velocities = _sample_uniform(count=count, lower_limits=velocity_bounds[0],
        upper_limits=velocity_bounds[1])


    type_list: list[str] = []
    for mode, n in composition.items():
        type_list.extend([mode] * n)

    np.random.shuffle(type_list) # interleave so spawn boids not in blocks

    boids = []
    for i in range(count):
        mode = type_list[i]
        mult = (speed_mults or {}).get(mode, 1.0)
        boids.append(
            Boid(positions[:, i],
                velocities[:, i],
                boid_type=mode,
                max_speed=max_speed * mult,
                perception_radius=perception,
                variation=variation,
                exhausted_speed_mult=exhausted_speed_mult,
                exhausted_threshold=exhausted_threshold
            )
        )


    return Flock(boids=boids,
        bounds=bounds,
        sep_weight=sep_weight,
        coh_weight=coh_weight,
        ali_weight=ali_weight,
        perception=perception,
        separation=separation,
        boundary_margin=boundary_margin,
        boundary_weight=boundary_weight,
        flee_weight=flee_weight,
        chase_weight=chase_weight,
        catch_radius=catch_radius,
        prey_health_drain=prey_health_drain,
        predator_stamina_drain=predator_stamina_drain,
        predator_stamina_regen=predator_stamina_regen
        )
