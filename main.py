from config import (
    ALIGNMENT_WEIGHT,
    BOID_COUNT,
    BOUNDARY_MARGIN,
    BOUNDARY_WEIGHT,
    COHESION_WEIGHT,
    MAX_SPEED,
    PERCEPTION_RADIUS,
    SEPARATION_RADIUS,
    SEPARATION_WEIGHT,
    VELOCITY_LOWER,
    VELOCITY_UPPER,
    POSITION_LOWER,
    POSITION_UPPER,
    LIMITS,
)
import numpy as np
from initialization import create_flock
from animation import BoidsAnimation


def main():


    flock= create_flock(
        count=BOID_COUNT,
        bounds=LIMITS,
        position_bounds=np.array([POSITION_LOWER, POSITION_UPPER]),
        velocity_bounds=np.array([VELOCITY_LOWER, VELOCITY_UPPER]),
        sep_weight=SEPARATION_WEIGHT,
        ali_weight=ALIGNMENT_WEIGHT,
        coh_weight=COHESION_WEIGHT,
        perception=PERCEPTION_RADIUS,
        separation=SEPARATION_RADIUS,
        max_speed=MAX_SPEED,
        boundary_margin=BOUNDARY_MARGIN,
        boundary_weight=BOUNDARY_WEIGHT
    )
    animation = BoidsAnimation(flock=flock)

    animation.run()


if __name__ == "__main__":
    main()
