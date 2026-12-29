from config import (
    BOID_COUNT,
    VELOCITY_LOWER,
    VELOCITY_UPPER,
    POSITION_LOWER,
    POSITION_UPPER,
    LIMITS,
)

from initialization import new_flock
from animation import BoidsAnimation


def main():

    velocities = new_flock(
        count=BOID_COUNT,
        lower_limits=VELOCITY_LOWER,
        upper_limits=VELOCITY_UPPER,
    )

    positions = new_flock(
        count=BOID_COUNT,
        lower_limits=POSITION_LOWER,
        upper_limits=POSITION_UPPER,
    )

    animation = BoidsAnimation(
        positions=positions,
        velocities=velocities,
        limits=LIMITS,
    )

    animation.run()


if __name__ == "__main__":
    main()