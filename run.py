import sys
from PySide6.QtWidgets import QApplication
from src.controller.app_controller import AppController

if __name__ == "__main__":
    app = QApplication(sys.argv)
    controller = AppController()
    controller.start()
    sys.exit(app.exec())