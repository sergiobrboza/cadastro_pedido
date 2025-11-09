from src.views.inicial_view import TelaInicialView

class InicialController:
    def __init__(self, app_controller):
        self.app = app_controller
        self.view = TelaInicialView()
        self._conectar_eventos()

    def _conectar_eventos(self):
        self.view.btn_cad_cliente.clicked.connect(self.app.abrir_tela_cliente)

    def show_view(self):
        self.view.show()

    def close_view(self):
        self.view.close()