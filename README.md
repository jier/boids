# Boids

A small Boids flocking simulation (separation, alignment, cohesion), animated with matplotlib and PyQT6.

**TLDR**
```bash
uv sync
uv run python main.py
```
and here the commandline options to get you going:
```bash
usage: main.py [-h] [-n BOIDS] [-s SIZE] [-t NEIGHBORS] [-c CROSS_TIME] [--qt] [-p PREDATORS]

Boids simulation - predator/prey/vanilla flocking

options:
  -h, --help            show this help message and exit
  -n, --boids BOIDS     Number of boids (default: 100)
  -s, --size SIZE       World size (square, in px) (default: 240)
  -t, --neighbors NEIGHBORS
                        Target neighbors per boid (controls perception) (default: 15)
  -c, --cross-time CROSS_TIME
                        Frames to cross the world at max speed (default: 40)
  --qt                  Use PyQt visualizer (default: matplotlib) (default: False)
  -p, --predators PREDATORS
                        Initial predator count (default: auto 3%) (default: None)
```

# Goal

Mostly personal, to get back in touch with programming just for fun. And to have to program something which is related to a nature phenomenon. Something different than just regular work.


# Idea

Right now Boids emergent behaviours are driven by only four knobs: 
- BOID_COUNT, 
- WORLD_SIZE, 
- TARGET_NEIGHBORS AND CROSS_TIME.

Values can be found in `config.py`. With only these four we derive most of the flocking behaviour. This helps manage the complexity, otherwise you are left with lots of knobs to configure to get it right for you and to see the flocking behaviour.

I have separated the code in the following way:
- boid.py holds the DATA a boid can have.
- flock.py is the one handling the emerging flocking logic of list of boid objects.
- initialization.py is where we configure all that we need to know about the flock, boids and the uniformly sampled start position and velocity coordinates.
- visualizer.py is an abstract base class visualizer and it has now been implemented by the matplotlib or PyQT6 visualizer. The visualizer redraw every flock interaction step.
- main.py is just an entry point executing the visualization of the logic in flock.py with the default visualizer to be QT canvas. 

A bit of fun on the QT visualizer, you can switch `vanilla` boids to `predator` boids and back. set the parameter -p/--predators to `0` otherwise you would always have 30% predator present. The default ratio are: `30%` predators, `10%` vanillia boids (they just chill and do their thing) and the remainders are `prey`.  
The matplotlib visualizer does not support the `Vanilla -> Predator` toggle. And I am not intended to solve that. 

# Future Idea

Future me, whenever I cannot sleep and I'd like to stay up all night fiddeling some line of code just for fun.  Create flock.py to support other emergent systems, like `ants, bees, schools of X`. And of course as most of the code is for python standard fast with vectorization, I could rewrite the code first in `C++` using `Eigen` library. Or try to write this in Go? I am saving some for future me. But if you want to chime along, let me know. 

# Algorithme of Flock
For the algorithme lover
```
For each boid i:
  0. if not boid.is_alive: skip
  1. Find neighbors via spatial grid (3×3 cells)
  2. Compute distances to all neighbors
  3. Split same-type neighbors:
       sep_mask   = 0 < dists < separation
       flock_mask = separation < dists < perception
  4. Separation  = Σ (diff/dist)·(1 - dist/sep_radius) over sep_mask
  5. Alignment   = (mean neighbor vel) - my vel,  over flock_mask
  6. Cohesion    = (mean neighbor pos) - my pos,  over flock_mask
  7. net_force   = sep_w·sep + ali_w·ali + coh_w·coh
  8. Cross-type:  for each neighbor of different type:
       prey + predator  → flee  = (diff/dist)·flee_w
       predator + prey  → chase = (-diff/dist)·(1 - dist/perception)·chase_w
                            mark boid.is_chasing = True
  9. velocity   += net_force + boundary_force
 10. velocity   = clip(velocity, ±effective_max_speed)   ← NOT max_speed
 11. position   += velocity
 12. position   = clip(position, 0, bounds)

After all boids moved:
 13. For each alive predator:
       if is_chasing: stamina -= drain
       else:          stamina += regen
       for each alive prey within catch_radius:
           prey.health -= drain
           if prey.health <= 0: prey.is_alive = False   
```
