import numpy as np

#-------- MAIN KNOBS TO TWIST -------------------------------------------
BOID_COUNT = 100
WORLD_SIZE = 240 # SQUARE WORLD (WORLD_SIZE, WORLD_SIZE)
TARGET_NEIGHBORS = 15 # HOW MANY BOIDS EACH BOID SHOULD SEE ON AVERAGE
CROSS_TIME = 40 #FRAMES TO CROSS THE WORLD AT MAX SPEED
#------------------------------------------------------------------------

def derive(boid_count = BOID_COUNT, world_size = WORLD_SIZE,
    target_neighbors = TARGET_NEIGHBORS, cross_time = CROSS_TIME,
    predator_count = None):
    world_area = world_size ** 2
    b_count = boid_count

    max_speed = world_size / cross_time #KNOB TO REGULATE, TOO FAST THEY WILL NOT FLOCK

    perception = np.sqrt(target_neighbors * world_area/ (b_count* np.pi))

    separation = perception * 0.25
    boundary_margin = perception * 0.6
    boundary_weight = max_speed * 0.5 # can reverse in ~2 frames at the edge
    if predator_count is None:
        predator_count = max(1, b_count // 30)
    vanilla_count = max(1, b_count // 10) # 10% regular boids
    prey_count  = b_count - predator_count - vanilla_count

    predator_speed_mult = 1.1 # predators slightly faster
    prey_speed_mult = 0.9

    # Catch: predator within this distance drains prey health
    # BOID_COUNT / PREY_HEALTH_DRAIN = number catches to kill e.g 100/45 = 3 catches to kill
    catch_radius = max_speed * 1.5
    prey_health_drain = 35.0

    #Stamina: drain per frame while chasing, regenerate per frame while idle.
    # Tuned so predator can chase for approx 12 frames before hitting threshold
    stamina_drain = 2.0 # (100-30)/2.0 = 35 frames till exhaustion
    stamina_regen = 1.0 # 70 frames to fully recover from threshold
    exhausted_threshold = 30.0
    exhausted_speed_mult = 0.5

    return {
        "BOID_COUNT" : b_count,
        "LIMITS" : np.array([WORLD_SIZE, WORLD_SIZE]),
        "POSITION_LOWER" : np.array([10, 10]),
        "POSITION_UPPER" : np.array([WORLD_SIZE - 10, WORLD_SIZE - 10]),
        "VELOCITY_LOWER" : np.array([-max_speed * 0.5, -max_speed * 0.5 ]),
        "VELOCITY_UPPER" : np.array([max_speed * 0.5, max_speed * 0.5]),
        "MAX_SPEED" : max_speed,
        "PERCEPTION_RADIUS" : perception, #KNOB TO PUSH STRONGER GROUP BEHAVIOUR, COHESION + ALIGNMENT, 20% world width
        "SEPARATION_RADIUS" : separation,  #KNOB TO PUSH TO KEEP BOID APART, 25% of perception
        "SEPARATION_WEIGHT" : 0.8, #KNOB TO KEEP FLOCK FROM CLUMPING
        "ALIGNMENT_WEIGHT" : 1.0, #KNOB TO MAKE FLOCK ALIGNMENT VISIBLE
        "COHESION_WEIGHT" : 1.0, #KNOB TO PULL BOIDS IN VISIBLE GROUP
        "BOUNDARY_MARGIN" : boundary_margin, # start pushing boids back within boundary_margin px of edge
        "BOUNDARY_WEIGHT" : boundary_weight, # how hard boid get pushed at the edge
        "COMPOSITION" : {"predator": predator_count, "prey": prey_count, "vanilla": vanilla_count}, # A division of 30-10-60 30% predator, 60% prey 10 % regular boid
        "SPEED_MULTS" : {"predator": predator_speed_mult, "prey": prey_speed_mult},
        "FLEE_WEIGHT" : 1.5,
        "CHASE_WEIGHT" : 1.2,
        "VARIATION" : 0.15, # 15% spread around the nominal value for boid  max speed and perception radius
        "CATCH_RADIUS" : catch_radius,
        "EXHAUSTED_THRESHOLD" : exhausted_threshold,
        "EXHAUSTED_SPEED_MULT": exhausted_speed_mult,
        "PREDATOR_STAMINA_DRAIN": stamina_drain,
        "PREDATOR_STAMINA_REGEN": stamina_regen,
        "PREY_HEALTH_DRAIN": prey_health_drain,

    }

cfg = derive()
