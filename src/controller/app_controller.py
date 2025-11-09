from src.controller.inicial_controller import InicialController
from src.controller.cliente_controller import ClienteController
from src.model.acess_cliente import AcessCliente

class AppController:
    def __init__(self):
        self.tela_inicial = None
        self.tela_cliente = None

        self.tela_cliente = ClienteController(self)
        self.acess_cliente = AcessCliente()

    def start(self):
        self.abrir_tela_inicial()

    def abrir_tela_inicial(self):
        self.tela_inicial = InicialController(self)
        self.tela_inicial.view.show()

    def abrir_tela_cliente(self):
        self.tela_inicial.view.close()
        self.tela_cliente.show_view()

    def voltar_tela_inicial(self):
        self.tela_cliente.close_view()
        self.abrir_tela_inicial()

    def apagar_cliente(self, codcliente):
        self.acess_cliente.apagar_cliente(codcliente)

    def salvar_cliente(self, nome, telefone):
        self.acess_cliente.cadastrar_cliente(nome, telefone)

    def buscar_cliente(self, nome):
        dados = self.acess_cliente.buscar_cliente(nome)
        self.tela_cliente.cliente_tabela(dados)

    def editar_nome(self, codcliente, nome):
        self.acess_cliente.editar_nome(codcliente, nome)

    def editar_telefone(self, codcliente, telefone):
        self.acess_cliente.editar_telefone(codcliente, telefone)