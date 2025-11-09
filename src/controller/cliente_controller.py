from src.views.cliente_view import CadastroClienteView
from PySide6.QtWidgets import QMessageBox, QTableWidgetItem

class ClienteController:
    def __init__(self, app_controller):
        self.app = app_controller

        self.view_cadastro = CadastroClienteView()
        self._conectar_eventos()
    
    def _conectar_eventos(self):
        self.view_cadastro.btn_voltar.clicked.connect(self.app.voltar_tela_inicial)
        self.view_cadastro.btn_salvar.clicked.connect(self.salvar_cliente)
        self.view_cadastro.btn_buscar.clicked.connect(self.buscar_nome)
        self.view_cadastro.btn_excluir.clicked.connect(self.apagar_cliente)
        self.view_cadastro.btn_editar.clicked.connect(self.editar_campos)
    
    def show_view(self):
        self.view_cadastro.show()

    def close_view(self):
        self.view_cadastro.close()

    def salvar_cliente(self):
        nome, telefone = self.view_cadastro.get_cliente()

        nome = nome.strip()
        telefone = telefone.strip()

        if nome == "":
            QMessageBox.warning(self.view_cadastro, "Aviso", "O campo Nome é obrigatório!")
            return

        self.app.acess_cliente.cadastrar_cliente(nome, telefone)
        QMessageBox.information(self.view_cadastro, "Sucesso", "Cliente cadastrado com sucesso!")

    def buscar_nome(self):
        nome = self.view_cadastro.get_nome_busca()
        if nome == "":
            QMessageBox.warning(self.view_cadastro, "Aviso", "O campo Buscar é obrigatório!")
            return
        dados = self.app.acess_cliente.buscar_cliente(nome)
        QMessageBox.information(self.view_cadastro, "Sucesso", "Busca Realizada")
        self.cliente_tabela(dados)
        
    def cliente_tabela(self, dados):
        tabela = self.view_cadastro.tabela_clientes
        tabela.setRowCount(0)

        for linha in dados:
            row = tabela.rowCount()
            tabela.insertRow(row)
            for coluna, valor in enumerate(linha):
                tabela.setItem(row, coluna, QTableWidgetItem(str(valor)))

    def apagar_cliente(self):
        linha = self.view_cadastro.tabela_clientes.currentRow()
        if linha == -1:
            QMessageBox.warning(self.view_cadastro, "Aviso", "Selecione um cliente para excluir!")
            return

        codcliente = self.view_cadastro.tabela_clientes.item(linha, 0).text()

        resposta = QMessageBox.question(
            self.view_cadastro,
            "Confirmar Exclusão",
            f"Desativar o cliente de código {codcliente}?",
            QMessageBox.Yes | QMessageBox.No
        )

        if resposta == QMessageBox.No:
            return
        elif resposta == QMessageBox.Yes:
            return self.app.apagar_cliente(codcliente)

    def editar_campos(self):
        nome, telefone = self.view_cadastro.get_cliente()

        nome = nome.strip()
        telefone = telefone.strip()

        linha = self.view_cadastro.tabela_clientes.currentRow()
        if linha == -1:
            QMessageBox.warning(self.view_cadastro, "Aviso", "Selecione um cliente para editar!")
            return

        codcliente = self.view_cadastro.tabela_clientes.item(linha, 0).text()

        if nome == '' and telefone == '':
            QMessageBox.warning(self.view_cadastro, "Aviso", "Escreva em pelo menos um dos campos (Nome/Telefone).")
            return

        if nome != '':
            self.app.editar_nome(codcliente, nome)

        if telefone != '':
            self.app.editar_telefone(codcliente, telefone)

        QMessageBox.information(self.view_cadastro, "Sucesso", "Cliente atualizado com sucesso!")
