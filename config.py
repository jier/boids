import numpy as np

VARIATION = 0.15 # 15% spread around the nominal value for boid  max speed and perception radius
BOID_COUNT = 100
MAX_SPEED = 4.0 #KNOB TO REGULATE, TOO FAST THEY WILL NOT FLOCK

VELOCITY_LOWER = np.array([-1.0, -1.0])
VELOCITY_UPPER = np.array([3.9, 3.9])

POSITION_LOWER = np.array([10, 10])
POSITION_UPPER = np.array([200, 200])

LIMITS = np.array([400, 400])

#  world_area = LIMITS_X * LIMITS_Y
# perception ≈ sqrt((BOID_COUNT * world_area) /(BOID_COUNT * π))

PERCEPTION_RADIUS = 80 #KNOB TO PUSH STRONGER GROUP BEHAVIOUR, COHESION + ALIGNMENT, 20% world width
SEPARATION_RADIUS = 20 #KNOB TO PUSH TO KEEP BOID APART, 25% of perception
SEPARATION_WEIGHT = 0.8 #KNOB TO KEEP FLOCK FROM CLUMPING
ALIGNMENT_WEIGHT = 1.0 #KNOB TO MAKE FLOCK ALIGNMENT VISIBLE
COHESION_WEIGHT = 1.0 #KNOB TO PULL BOIDS IN VISIBLE GROUP
BOUNDARY_MARGIN = 50     # start pushing boids back within 30px of edge
BOUNDARY_WEIGHT = 2.0    # how hard they get pushed

FLEE_WEIGHT = 1.5
CHASE_WEIGHT = 1.2
PREDATOR_SPEED_MULT = 1.1   # predators slightly faster
PREY_SPEED_MULT = 0.9
COMPOSITION = {"predator": 3, "prey": 97}
SPEED_MULTS = {"predator": PREDATOR_SPEED_MULT, "prey": PREY_SPEED_MULT}
