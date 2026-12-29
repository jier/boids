import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


import numpy as np
from flock import Flock
from visualizer import Visualizer

class MatPlotlibVisualizer(Visualizer):
    def __init__(self, flock: Flock) -> None:
        self.flock = flock
        self.fig = plt.figure()
        self.ax = plt.axes(
            xlim=(0, flock.bounds[0]),
            ylim=(0, flock.bounds[1]),
        )

        positions = self._positions()
        colors = self._colors()
        self.scatter = self.ax.scatter(
            positions[0], positions[1],
            c= colors,
            marker="o",
            edgecolors="k",
            linewidths=0.5,
            s=30
        )

    def start(self):
        _ = FuncAnimation(self.fig, self._tick, interval=50)
        plt.show()

    def close(self):
        plt.close(self.fig)


    def _tick(self, frame):
        self.flock.step()  # ← one tick of physics
        self.scatter.set_offsets(self._positions().T) # (2, N) -> (N, 2)
        return (self.scatter,)

    def _colors(self) -> np.ndarray:
        palette = {
            "predator": "red",
            "prey": "steelblue",
            "vanilla": "green"
        }
        return np.array([palette.get(b.mode, "green") for b in self.flock.boids])

    def _positions(self) -> np.ndarray:
        """Stack all boid positions into a (2, N) array for plotting."""
        return np.column_stack([b.position for b in self.flock.boids])
