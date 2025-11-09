from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton,
    QHBoxLayout, QTableWidget, QTableWidgetItem, QFrame
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QCursor

class CadastroClienteView(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cadastro de Cliente")
        self.setFixedSize(500, 430)

        main_layout = QVBoxLayout()

        main_layout.addWidget(QLabel("Nome:"))
        self.input_nome = QLineEdit()
        main_layout.addWidget(self.input_nome)

        main_layout.addWidget(QLabel("Telefone:"))
        self.input_telefone = QLineEdit()
        main_layout.addWidget(self.input_telefone)

        main_layout.addWidget(QLabel("Buscar cliente:"))
        self.input_buscar = QLineEdit()
        main_layout.addWidget(self.input_buscar)

        crud_layout = QHBoxLayout()
        self.btn_salvar = QPushButton("Salvar")
        self.btn_salvar.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_buscar = QPushButton("Buscar")
        self.btn_buscar.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_editar = QPushButton("Editar")
        self.btn_editar.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_excluir = QPushButton("Excluir")
        self.btn_excluir.setCursor(QCursor(Qt.PointingHandCursor))

        for btn in [self.btn_salvar, self.btn_buscar, self.btn_editar, self.btn_excluir]:
            crud_layout.addWidget(btn)

        main_layout.addLayout(crud_layout)

        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        main_layout.addWidget(line)

        main_layout.addWidget(QLabel("Clientes cadastrados:"))
        self.tabela_clientes = QTableWidget()
        self.tabela_clientes.setColumnCount(3)
        self.tabela_clientes.setHorizontalHeaderLabels(["Código", "Nome", "Telefone"])

        self.tabela_clientes.setColumnWidth(0, 80)
        self.tabela_clientes.setColumnWidth(1, 240)
        self.tabela_clientes.setColumnWidth(2, 200)
        main_layout.addWidget(self.tabela_clientes)

        footer_layout = QHBoxLayout()
        footer_layout.addStretch()
        self.btn_voltar = QPushButton("Voltar")
        self.btn_voltar.setCursor(QCursor(Qt.PointingHandCursor))
        footer_layout.addWidget(self.btn_voltar)
        main_layout.addLayout(footer_layout)

        self.setLayout(main_layout)

    def get_cliente(self):
        nome = self.input_nome.text()
        telefone = self.input_telefone.text()
        return nome, telefone

    def get_nome_busca(self):
        return self.input_buscar.text()

