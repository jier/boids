import argparse
import sys
from config import derive
import numpy as np
from initialization import create_flock
from matplotlib_visualizer import MatPlotlibVisualizer
from pyqt_visualizer import PyQtVisualizer


def parse_args():
    parser = argparse.ArgumentParser(
        description="Boids simulation - predator/prey/vanilla flocking",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("-n", "--boids", type=int, default=100,
        help="Number of boids")
    parser.add_argument("-s","--size", type=int, default=240,
        help="World size (square, in px)")
    parser.add_argument("-t","--neighbors", type=int, default=15,
        help="Target neighbors per boid (controls perception)")
    parser.add_argument("-c","--cross-time", type=int, default=40,
        help="Frames to cross the world at max speed")
    parser.add_argument("--qt", action='store_true',
        help="Use PyQt visualizer (default: matplotlib)")
    parser.add_argument("-p","--predators", type=int, default=None,
        help="Initial predator count (default: auto 30%%)")

    return parser.parse_args()


def main():
    args = parse_args()

    cfg  = derive(
        boid_count = args.boids,
        world_size = args.size,
        target_neighbors = args.neighbors,
        cross_time = args.cross_time,
        predator_count=args.predators
    )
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
    if args.qt:
        viz  = PyQtVisualizer(flock=flock)
    else:
        viz = MatPlotlibVisualizer(flock=flock)

    try:
        viz.start()
    except KeyboardInterrupt:
        print("\nSimulation stopped.")
    finally:
        viz.close()

if __name__ == "__main__":
    main()
