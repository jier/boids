import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# from simulation import update_boids
import numpy as np
from flock import Flock

# class BoidsAnimation:

#     def __init__(self, positions, velocities, limits):
#         self.positions = positions
#         self.velocities = velocities
#         self.limits = limits

#         self.fig = plt.figure()
#         self.ax = plt.axes(xlim=(0, limits[0]), ylim=(0, limits[1]))

#         self.scatter = self.ax.scatter(
#             positions[0, :],
#             positions[1, :],
#             marker="o",
#             edgecolors="k",
#             linewidths=0.5,
#         )

#     def animate(self, frame):
#         update_boids(self.positions, self.velocities)
#         self.scatter.set_offsets(self.positions.T)
#         return (self.scatter,)

#     def run(self):
#         animation = FuncAnimation(
#             self.fig,
#             self.animate,
#             interval=50
#         )
#         plt.show()
#

class BoidsAnimation:
    def __init__(self, flock: Flock):
        self.flock = flock
        self.fig = plt.figure()
        self.ax = plt.axes(
            xlim=(0, flock.bounds[0]),
            ylim=(0, flock.bounds[1]),
        )
        self.scatter = self.ax.scatter(*self._positions())

    def _positions(self) -> np.ndarray:
        """Stack all boid positions into a (2, N) array for plotting."""
        return np.column_stack([b.position for b in self.flock.boids])

    def animate(self, frame):
        self.flock.step()  # ← one tick of physics
        self.scatter.set_offsets(self._positions().T) # (2, N) -> (N, 2)
        return (self.scatter,)

    def run(self):
        anim = FuncAnimation(self.fig, self.animate, interval=50)
        plt.show()
