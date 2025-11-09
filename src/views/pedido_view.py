from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QHBoxLayout

class Pedido(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Pedido")
        self.setFixedSize(400, 300)

        layout_principal = QVBoxLayout()