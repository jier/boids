import signal

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.lines import Line2D


import numpy as np
from flock import Flock
from visualizer import Visualizer

class MatPlotlibVisualizer(Visualizer):
    def __init__(self, flock: Flock) -> None:
        self.anim = None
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
        legend_handles = [
            Line2D([0], [0], marker='o', color='w',
                markerfacecolor='red', markersize=8,
                label='Predator'),
            Line2D([0], [0], marker='o', color='w',
                markerfacecolor='steelblue', markersize=8,
                label='Prey'),
            Line2D([0], [0], marker='o', color='w',
                markerfacecolor='green', markersize=8,
                label='Vanilla'),
        ]
        self.ax.legend(handles=legend_handles, loc='upper right', fontsize=9)

        self.count_text = self.ax.text(
            0.02, 0.98, '', transform=self.ax.transAxes,
            fontsize=9, verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5)
        )

    def start(self):
        self.anim = FuncAnimation(self.fig, self._tick, interval=50)
        signal.signal(signal.SIGINT, self._on_interrupt)
        plt.show()

    def _on_interrupt(self, signmu: int, frame):
        self.anim.event_source.stop()
        plt.close(self.fig)
    def close(self):
        if self.anim is not None:
            try:
                self.anim.event_source.stop()
            except (AttributeError, RuntimeError):
                pass #handles the race condition when matplotlib already closes the animation
        plt.close(self.fig)


    def _tick(self, frame):
        self.flock.step()  # ← one tick of physics
        sizes = np.array([30 if boid.is_alive else 0 for boid in self.flock.boids]) # filter out dead boids
        self.scatter.set_offsets(self._positions().T) # (2, N) -> (N, 2)
        self.scatter.set_sizes(sizes)

        # update count
        prey_alive = sum(1 for b in self.flock.boids if b.mode == "prey" and b.is_alive)
        prey_total = sum(1 for b in self.flock.boids if b.mode == "prey")
        pred_alive = sum(1 for b in self.flock.boids if b.mode == "predator" and b.is_alive)
        vanilla_alive = sum(1 for b in self.flock.boids if b.mode == "vanilla" and b.is_alive)
        self.count_text.set_text(f"Prey: {prey_alive}/{prey_total} | Pred: {pred_alive} | Vanilla: {vanilla_alive}")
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
