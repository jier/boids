from collections import defaultdict

import numpy as np
from boid import Boid
from config import CHASE_WEIGHT, FLEE_WEIGHT

class Flock:
    def __init__(
        self, boids: list[Boid],
        bounds: np.ndarray,
        perception: float,
        separation: float,
        sep_weight: float,
        ali_weight: float,
        boundary_margin: int,
        boundary_weight: float,
        coh_weight:float) -> None:

        self.boids = boids
        self.bounds = bounds # shape (2, ) is (x_max, y_max)
        self.cell_size = perception * 1.15
        self.perception = perception
        self.separation = separation
        self.sep_weight = sep_weight
        self.ali_weight = ali_weight
        self.coh_weight = coh_weight
        self.boundary_margin = boundary_margin
        self.boundary_weight = boundary_weight

    def step(self) -> None:
        """Run one simulation tick. Mutate boid positions/velocities in place"""
        forces = self._flocking_forces()
        for i, boid in enumerate(self.boids):
            boid.velocity += forces[i]
            boid.velocity += self._boundary_force(boid)
            boid.velocity = np.clip(boid.velocity, -boid.max_speed, boid.max_speed)
            boid.position += boid.velocity
            # wrap or bounce at self.bounds
            boid.position = np.clip(boid.position, 0, self.bounds)

    def _build_grid(self) -> dict[tuple[int, int], list[int]]:
        """Map (cell_x, cell_y) -> [boid indices]. Rebuild each tick."""
        grid = defaultdict(list)
        for i, boid in enumerate(self.boids):
            cell_x, cell_y = int(boid.position[0] // self.cell_size), int(boid.position[1] // self.cell_size)
            grid[(cell_x, cell_y)].append(i)
        return grid

    def _neighbours_of(self, my_position: int, grid: dict) -> np.ndarray:
        """Return indices of boids in the  3x3 cells around boid's my_position"""
        cx = int(self.boids[my_position].position[0] // self.cell_size)
        cy = int(self.boids[my_position].position[1] // self.cell_size)

        indices = []
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                indices.extend(grid.get((cx + dx, cy + dy),[]))
        return np.array(indices)

    def _flocking_forces(self) -> np.ndarray:
        """Returns an (N, 2) array of net steering forces of boids.
        Repeat all alignment, collision and separation in one loop instead of three different loops for each.
        """
        grid = self._build_grid()
        n = len(self.boids)
        forces = np.zeros((n, 2))
        for i, boid in enumerate(self.boids):
                nbrs = self._neighbours_of(i, grid)
                if len(nbrs) == 0:
                    continue

                nbr_pos = np.array([self.boids[j].position for j in nbrs])
                nbr_vel = np.array([self.boids[j].velocity for j in nbrs])
                diffs = boid.position - nbr_pos
                dists = np.linalg.norm(diffs, axis=1)


                # Same type of boids
                same_idx = [k for k, j in enumerate(nbrs) if self.boids[j].mode == boid.mode]
                if len(same_idx) > 0:
                    d_s = dists[same_idx]
                    diff_s = diffs[same_idx]

                    sep_mask = (d_s < self.separation ) &  (d_s > 0)
                    flock_mask = (d_s < self.perception ) & (d_s > self.separation)

                    in_range = (d_s < self.perception) & (d_s > 0)

                    if not in_range.any():
                        continue

                    if sep_mask.any():
                        sep = ( # Force fades to 0 at the edge of separation radius
                            diff_s[sep_mask] / (d_s[sep_mask] + 1e-8)[:, None] *
                            (1.0 - d_s[sep_mask] / self.separation)[:, None]

                        ).sum(axis=0)
                    else:
                        sep = np.zeros(2)

                    # Alignment + cohesion: only from medium-distance boids (NOT the close ones)
                    if flock_mask.any():
                        ali = (nbr_vel[same_idx][flock_mask].mean(axis=0) - boid.velocity ) / boid.max_speed
                        coh = ( nbr_pos[same_idx][flock_mask].mean(axis=0) - boid.position ) / self.perception
                    else:
                        ali = np.zeros(2)
                        coh = np.zeros(2)

                    forces[i] = (sep * self.sep_weight
                                    + ali * self.ali_weight
                                    + coh * self.coh_weight)
                    for k, j in enumerate(nbrs):
                        other = self.boids[j]
                        dist = dists[k]
                        if dist == 0 or dist > self.perception:
                            continue

                        if boid.mode == "prey" and other.mode == "predator":
                            # prey sees predatorL: FLEE (inverted cohesion, no alignment)
                            flee = diffs[k] / (dist + 1e-8)
                            forces[i] += flee * FLEE_WEIGHT
                        elif boid.mode == "predator" and other.mode == "prey":
                            # predator sees prey: CHASE (strong cohesion, alignment towards prey)
                            chase = -diffs[k] / (dist + 1e-8)
                            forces[i] += chase * CHASE_WEIGHT
        return forces

    def _boundary_force(self, boid: Boid) -> np.ndarray:
        """Return inward force when boid is within margin of any edge"""
        force = np.zeros(2)
        margin = self.boundary_margin

        for axis in range(2):
            if boid.position[axis] < margin:
                force[axis] += (margin - boid.position[axis]) / margin
            elif boid.position[axis] > self.bounds[axis] - margin:
                overshoot = boid.position[axis] - (self.bounds[axis] - margin)
                force[axis] -= overshoot / margin

        return force * self.boundary_weight
