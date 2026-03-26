import sys
import os
import json
from PyQt6.QtWidgets import QApplication, QLabel, QWidget
from PyQt6.QtGui import QPixmap, QCursor
from PyQt6.QtCore import Qt, QTimer, QPoint

from core.state_manager import get_state

CONFIG_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config", "ui_config.json")
ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets", "mochi")

class MochiOverlay(QWidget):
    def __init__(self):
        super().__init__()
        
        # Frameless, transparent, strictly floating
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        self.label = QLabel(self)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        self.current_state = ""
        self.pixmaps = {}
        
        # Load the user states
        self.load_images()
        self.load_position()
        self.update_image("idle")
        
        # Setup polling timer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.check_state)
        # Checking every 100 ms allows smooth snappy reactions to the LLM agent
        self.timer.start(100)
        
        self.old_pos = None

    def load_images(self):
        states = ["idle", "listening", "thinking", "executing", "responding", "error"]
        os.makedirs(ASSETS_DIR, exist_ok=True)
        
        for s in states:
            path = os.path.join(ASSETS_DIR, f"{s}.png")
            if os.path.exists(path):
                original_pixmap = QPixmap(path)
                # Reduce by exactly 50% logic
                scaled_pixmap = original_pixmap.scaled(
                    int(original_pixmap.width() * 0.50),
                    int(original_pixmap.height() * 0.50),
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
                self.pixmaps[s] = scaled_pixmap
            else:
                self.pixmaps[s] = None

    def check_state(self):
        new_state = get_state()
        if new_state != self.current_state:
            self.update_image(new_state)

    def update_image(self, state: str):
        self.current_state = state
        pm = self.pixmaps.get(state)
        
        if pm and not pm.isNull():
            self.label.setPixmap(pm)
            self.label.adjustSize()
            self.resize(self.label.size())
            self.label.setStyleSheet("background: transparent;")
        else:
            # Fallback block if the user hasn't dropped the PNG file yet
            self.label.setText(f"[ {state.capitalize()} ]")
            self.label.setStyleSheet("color: white; background-color: rgba(30,30,40,200); padding: 10px; border-radius: 8px; font-weight: bold;")
            self.label.adjustSize()
            self.resize(self.label.size())

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.old_pos = event.globalPosition().toPoint()

    def mouseMoveEvent(self, event):
        if self.old_pos is not None:
            delta = event.globalPosition().toPoint() - self.old_pos
            self.move(self.pos() + delta)
            self.old_pos = event.globalPosition().toPoint()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.old_pos = None
            self.save_position()

    def load_position(self):
        if os.path.exists(CONFIG_PATH):
            try:
                with open(CONFIG_PATH, "r") as f:
                    data = json.load(f)
                    self.move(data.get("x", 100), data.get("y", 100))
                    return
            except Exception:
                pass
        self.move(100, 100)

    def save_position(self):
        os.makedirs(os.path.dirname(CONFIG_PATH), exist_ok=True)
        try:
            with open(CONFIG_PATH, "w") as f:
                json.dump({"x": self.pos().x(), "y": self.pos().y()}, f)
        except Exception:
            pass

def start_overlay():
    app = QApplication(sys.argv)
    window = MochiOverlay()
    window.show()
    sys.exit(app.exec())
