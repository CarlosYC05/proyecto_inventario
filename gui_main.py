import sys
from PyQt5.QtWidgets import QApplication
from src.servicios.gestor_inventario import GestorInventario
from src.servicios.autenticacion import GestorUsuarios
from src.servicios.gestor_ventas import GestorVentas
from src.gui.login import LoginWindow
from src.gui.admin import AdminMenu
from src.gui.vendedor import VendedorMenu
from src.gui.cliente import ClienteMenu

class MainApp:
    def __init__(self):
        self.app = QApplication(sys.argv)

        # Inicializar gestores
        self.gestor_inventario = GestorInventario()
        self.gestor_usuarios = GestorUsuarios()
        self.gestor_ventas = GestorVentas(self.gestor_inventario)

        # Usuarios por defecto
        self.gestor_usuarios.crear_usuario("admin", "admin123", "ADMIN")
        self.gestor_usuarios.crear_usuario("vendedor1", "vend123", "VENDEDOR")
        self.gestor_usuarios.crear_usuario("cliente1", "cli123", "CLIENTE")

        # Ventana de login
        self.login_window = LoginWindow(self.gestor_usuarios)
        self.login_window.login_successful.connect(self.on_login_successful)
        self.login_window.show()

    def on_login_successful(self, usuario):
        if usuario.es_admin():
            self.admin_menu = AdminMenu(self.gestor_inventario)
            self.admin_menu.logout_signal.connect(self.show_login)
            self.admin_menu.show()
        elif usuario.rol == "VENDEDOR":
            self.vendedor_menu = VendedorMenu(self.gestor_inventario, self.gestor_ventas, usuario)
            self.vendedor_menu.logout_signal.connect(self.show_login)
            self.vendedor_menu.show()
        elif usuario.rol == "CLIENTE":
            self.cliente_menu = ClienteMenu(self.gestor_inventario, self.gestor_ventas, usuario)
            self.cliente_menu.logout_signal.connect(self.show_login)
            self.cliente_menu.show()

    def show_login(self):
        self.login_window.show()

    def run(self):
        sys.exit(self.app.exec_())

if __name__ == "__main__":
    main_app = MainApp()
    main_app.run()