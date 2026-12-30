from operator import is_
import sys
from PyQt6.QtWidgets import QApplication, QCheckBox, QGraphicsScene, QGraphicsTextItem, QGraphicsView, QLabel, QMainWindow, QVBoxLayout, QWidget
from PyQt6.QtCore import QTimer, Qt
from PyQt6.QtGui import QBrush, QPen, QColor, QPainter, QFont
from visualizer import Visualizer

class BoidsCanvas(QGraphicsView):
    def __init__(self, scene):
        super().__init__(scene)
        self.setRenderHint(QPainter.RenderHint.Antialiasing)



class PyQtVisualizer(Visualizer):
    def __init__(self, flock):
        self.flock = flock
        self.app = QApplication(sys.argv)
        world_size = int(flock.bounds[0])
        self.boids_radius = max(2, world_size // 60) # scales with world

        self.window = QMainWindow()
        self.window.setWindowTitle("Boids")
        self.scene = QGraphicsScene()
        self.scene.setSceneRect(0, 0, world_size, world_size)
        self.view = BoidsCanvas(self.scene)
        self.window.setCentralWidget(self.view)
        self.view.setStyleSheet("background-color: #1a1a2e;")

        central = QWidget()
        layout = QVBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)
        layout.addWidget(self.view)

        self.count_label = QLabel("")
        self.count_label.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.count_label.setStyleSheet("color: #ccc; font-size: 11px;")
        layout.addWidget(self.count_label)

        self.toggle_btn = QCheckBox("Vanilla -> Predator")
        self.toggle_btn.setStyleSheet("color: #ccc; font-size: 11px;")
        self.toggle_btn.stateChanged.connect(self._toggle_vanilla)
        layout.addWidget(self.toggle_btn)
        self._vanilla_indices = [
            vanilla for vanilla, boid in enumerate(self.flock.boids)  if boid.mode == "vanilla"
        ]
        self.window.setCentralWidget(central)

        self.items = []
        self.palette = {
            "predator": QColor("#ff4444"),
            "prey": QColor("#4488ff"),
            "vanilla": QColor("#2ecc71")
        }

        for boid in self.flock.boids:
            color = QColor(self.palette.get(boid.mode, QColor("#2ecc71")))
            item = self.scene.addEllipse(
                boid.position[0] - self.boids_radius,
                boid.position[1] - self.boids_radius,
                2 * self.boids_radius, 2 * self.boids_radius,
                QPen(Qt.PenStyle.NoPen), QBrush(color)
            )
            self.items.append(item)

        legend = QGraphicsTextItem("🔴 Predator  🔵 Prey  🟢 Vanilla")
        legend.setFont(QFont('Helvetica', 9))
        legend.setDefaultTextColor(QColor("#cccccc"))
        legend.setPos(0, 0)
        self.scene.addItem(legend)

        self.timer = QTimer()
        self.timer.timeout.connect(self._tick)

    def start(self) -> None:
        self.window.show()
        self.timer.start(50)
        self.app.exec()

    def close(self) -> None:
        self.timer.stop()
        self.app.quit()

    def _tick(self):
        self.flock.step()
        for i, boid in enumerate(self.flock.boids):
            if boid.is_alive:
                self.items[i].setPos(boid.position[0] - self.boids_radius, boid.position[1] - self.boids_radius)
                self.items[i].show()
            else:
                self.items[i].hide()

        # update count
        prey_alive = sum(1 for b in self.flock.boids if b.mode == "prey" and b.is_alive)
        prey_total = sum(1 for b in self.flock.boids if b.mode == "prey")
        pred_alive = sum(1 for b in self.flock.boids if b.mode == "predator" and b.is_alive)
        vanilla_alive = sum(1 for b in self.flock.boids if b.mode == "vanilla" and b.is_alive)
        self.count_label.setText(
            f"Prey: {prey_alive}/{prey_total} | Pred: {pred_alive} | Vanilla: {vanilla_alive}",
        )

    def _toggle_vanilla(self, state:int):
        is_predator = bool(state)
        for i in self._vanilla_indices:
            boid = self.flock.boids[i]
            boid.mode = "predator" if is_predator else "vanilla"
            self.items[i].setBrush(QBrush(self.palette[boid.mode]))
