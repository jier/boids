import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

from simulation import update_boids


class BoidsAnimation:

    def __init__(self, positions, velocities, limits):
        self.positions = positions
        self.velocities = velocities
        self.limits = limits

        self.fig = plt.figure()
        self.ax = plt.axes(xlim=(0, limits[0]), ylim=(0, limits[1]))

        self.scatter = self.ax.scatter(
            positions[0, :],
            positions[1, :],
            marker="o",
            edgecolors="k",
            linewidths=0.5,
        )

    def animate(self, frame):
        update_boids(self.positions, self.velocities)
        self.scatter.set_offsets(self.positions.T)
        return (self.scatter,)

    def run(self):
        animation = FuncAnimation(
            self.fig,
            self.animate,
            interval=50
        )
        plt.show()