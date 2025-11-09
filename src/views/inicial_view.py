from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel
from PySide6.QtCore import Qt
from PySide6.QtGui import QCursor

class TelaInicialView(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Bem-vindo!")
        self.setFixedSize(200, 200)
        layout = QVBoxLayout()

        self.lbl_titulo = QLabel("O que deseja fazer?")
        self.lbl_titulo.setAlignment(Qt.AlignCenter)
        self.lbl_titulo.setStyleSheet("font-size: 16px; font-weight: bold;") 
        layout.addWidget(self.lbl_titulo)

        layout.addSpacing(20)

        self.btn_cad_cliente = QPushButton("Cadastrar Cliente")
        self.btn_cad_cliente.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_cad_cliente.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                font-size: 14px;
                padding: 10px 20px;
                border: none;
                border-radius: 5px;
                margin: 5px 0;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        layout.addWidget(self.btn_cad_cliente)

        self.btn_novo_pedido = QPushButton("Novo Pedido")
        self.btn_novo_pedido.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_novo_pedido.setStyleSheet("""
            QPushButton {
                background-color: #008CBA;
                color: white;
                font-size: 14px;
                padding: 10px 20px;
                border: none;
                border-radius: 5px;
                margin: 5px 0;
            }
            QPushButton:hover {
                background-color: #007bb5;
            }
        """)
        layout.addWidget(self.btn_novo_pedido)

        self.setLayout(layout)