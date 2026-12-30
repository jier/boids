from config import cfg
import numpy as np
from initialization import create_flock
from matplotlib_visualizer import MatPlotlibVisualizer


def main():

    flock= create_flock(
        count=cfg["BOID_COUNT"],
        bounds=cfg["LIMITS"],
        position_bounds=np.array([cfg["POSITION_LOWER"], cfg["POSITION_UPPER"]]),
        velocity_bounds=np.array([cfg["VELOCITY_LOWER"], cfg["VELOCITY_UPPER"]]),
        sep_weight=cfg["SEPARATION_WEIGHT"],
        ali_weight=cfg["ALIGNMENT_WEIGHT"],
        coh_weight=cfg["COHESION_WEIGHT"],
        perception=cfg["PERCEPTION_RADIUS"],
        separation=cfg["SEPARATION_RADIUS"],
        max_speed=cfg["MAX_SPEED"],
        boundary_margin=cfg["BOUNDARY_MARGIN"],
        boundary_weight=cfg["BOUNDARY_WEIGHT"],
        composition=cfg["COMPOSITION"],
        speed_mults=cfg["SPEED_MULTS"],
        flee_weight=cfg["FLEE_WEIGHT"],
        chase_weight=cfg["CHASE_WEIGHT"],
        variation=cfg["VARIATION"],
        catch_radius=cfg["CATCH_RADIUS"],
        prey_health_drain=cfg["PREY_HEALTH_DRAIN"],
        predator_stamina_drain=cfg["PREDATOR_STAMINA_DRAIN"],
        predator_stamina_regen=cfg["PREDATOR_STAMINA_REGEN"],
        exhausted_threshold=cfg["EXHAUSTED_THRESHOLD"],
        exhausted_speed_mult=cfg["EXHAUSTED_SPEED_MULT"],
    )

    viz = MatPlotlibVisualizer(flock=flock)
    viz.start()
    viz.close()


if __name__ == "__main__":
    main()
