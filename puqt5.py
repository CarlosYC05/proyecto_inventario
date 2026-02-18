import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QMessageBox
)

# -------------------------------------------------
# Ventana genérica (placeholders del menú)
# -------------------------------------------------
class VentanaSimple(QWidget):
    def __init__(self, titulo, texto):
        super().__init__()
        self.setWindowTitle(titulo)
        self.setGeometry(300, 200, 300, 150)

        layout = QVBoxLayout()
        layout.addWidget(QLabel(texto))
        layout.addWidget(QPushButton("Cerrar", clicked=self.close))
        self.setLayout(layout)

# -------------------------------------------------
# Ventana Registro de Producto
# -------------------------------------------------
class VentanaRegistroProducto(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Registrar Producto")
        self.setGeometry(300, 200, 300, 350)

        layout = QVBoxLayout()

        self.txtCodigo = QLineEdit()
        self.txtCodigo.setPlaceholderText("Código")

        self.txtNombre = QLineEdit()
        self.txtNombre.setPlaceholderText("Nombre")

        self.txtPrecioCompra = QLineEdit()
        self.txtPrecioCompra.setPlaceholderText("Precio compra")

        self.txtPrecioVenta = QLineEdit()
        self.txtPrecioVenta.setPlaceholderText("Precio venta")

        self.txtStockInicial = QLineEdit()
        self.txtStockInicial.setPlaceholderText("Stock inicial")

        self.txtStockMinimo = QLineEdit()
        self.txtStockMinimo.setPlaceholderText("Stock mínimo")

        self.txtCategoria = QLineEdit()
        self.txtCategoria.setPlaceholderText("Categoría (opcional)")

        btnRegistrar = QPushButton("Registrar producto")
        btnRegistrar.clicked.connect(self.registrar_producto)

        layout.addWidget(QLabel("Registro de Producto"))
        for w in [
            self.txtCodigo, self.txtNombre,
            self.txtPrecioCompra, self.txtPrecioVenta,
            self.txtStockInicial, self.txtStockMinimo,
            self.txtCategoria, btnRegistrar
        ]:
            layout.addWidget(w)

        self.setLayout(layout)

    def registrar_producto(self):
        try:
            if not self.txtCodigo.text().strip():
                raise ValueError("El código no puede estar vacío")

            QMessageBox.information(
                self,
                "Éxito",
                "Producto registrado correctamente"
            )
            self.close()

        except ValueError as e:
            QMessageBox.warning(self, "Error", str(e))



# -------------------------------------------------
# Menú Administrador
# -------------------------------------------------
class MenuAdministrador(QWidget):
    def __init__(self, usuario):
        super().__init__()
        self.setWindowTitle("Menú Administrador")
        self.setGeometry(100, 100, 320, 420)

        # Ventanas
        self.v_registro = VentanaRegistroProducto()
        self.v_listar = VentanaSimple("Listar productos", "Listado de productos")
        self.v_editar = VentanaSimple("Editar producto", "Edición de producto")
        self.v_eliminar = VentanaSimple("Eliminar producto", "Eliminación de producto")
        self.v_stock = VentanaSimple("Gestión de stock", "Entrada / Salida / Stock mínimo")

        layout = QVBoxLayout()

        layout.addWidget(QLabel(f"Bienvenido, {usuario} (rol: ADMIN)"))
        layout.addWidget(QLabel("=== MENÚ ADMINISTRADOR ==="))

        btn1 = QPushButton("1. Registrar producto")
        btn2 = QPushButton("2. Listar productos")
        btn3 = QPushButton("3. Editar producto")
        btn4 = QPushButton("4. Eliminar producto")
        btn5 = QPushButton("5. Registrar entrada de stock")
        btn6 = QPushButton("6. Registrar salida de stock")
        btn7 = QPushButton("7. Productos bajo stock mínimo")
        btn0 = QPushButton("0. Salir")

        btn1.clicked.connect(self.v_registro.show)
        btn2.clicked.connect(self.v_listar.show)
        btn3.clicked.connect(self.v_editar.show)
        btn4.clicked.connect(self.v_eliminar.show)
        btn5.clicked.connect(self.v_stock.show)
        btn6.clicked.connect(self.v_stock.show)
        btn7.clicked.connect(self.v_stock.show)
        btn0.clicked.connect(self.close)

        for btn in [btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn0]:
            layout.addWidget(btn)

        self.setLayout(layout)

# -------------------------------------------------
# Ventana Inicio de Sesión
# -------------------------------------------------
class VentanaLogin(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Inicio de Sesión")
        self.setGeometry(200, 200, 300, 200)

        layout = QVBoxLayout()

        self.txtUsuario = QLineEdit()
        self.txtUsuario.setPlaceholderText("Usuario")

        self.txtPassword = QLineEdit()
        self.txtPassword.setPlaceholderText("Contraseña")
        self.txtPassword.setEchoMode(QLineEdit.Password)

        btnLogin = QPushButton("Iniciar sesión")
        btnLogin.clicked.connect(self.validar_login)

        layout.addWidget(QLabel("=== INICIO DE SESIÓN ==="))
        layout.addWidget(self.txtUsuario)
        layout.addWidget(self.txtPassword)
        layout.addWidget(btnLogin)

        self.setLayout(layout)

    def validar_login(self):
        usuario = self.txtUsuario.text()
        password = self.txtPassword.text()

        # Validación simple (equivalente a consola)
        if usuario == "admin" and password == "admin123":
            QMessageBox.information(
                self,
                "Acceso correcto",
                f"Bienvenido, {usuario} (rol: ADMIN)"
            )
            self.menu = MenuAdministrador(usuario)
            self.menu.show()
            self.close()
        else:
            QMessageBox.warning(self, "Error", "Usuario o contraseña incorrectos")

# -------------------------------------------------
# Ejecución
# -------------------------------------------------
app = QApplication(sys.argv)
login = VentanaLogin()
login.show()
sys.exit(app.exec_())