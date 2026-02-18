from PyQt5.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox, QDialog, QInputDialog
from PyQt5.QtCore import pyqtSignal, Qt
from PyQt5.QtGui import QIcon

class ClienteMenu(QWidget):
    logout_signal = pyqtSignal()

    def __init__(self, gestor_inventario, gestor_ventas, usuario):
        super().__init__()
        self.gestor_inventario = gestor_inventario
        self.gestor_ventas = gestor_ventas
        self.usuario = usuario
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Menú Cliente")
        self.setGeometry(200, 200, 600, 400)

        # Aplicar estilos globales
        self.setStyleSheet("""
            QWidget {
                background-color: #f0f0f0;
                font-family: Arial, sans-serif;
                font-size: 12px;
            }
            QLabel {
                font-size: 16px;
                font-weight: bold;
                color: #333;
                margin: 10px;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 10px;
                font-size: 14px;
                border-radius: 5px;
                margin: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton#logout {
                background-color: #f44336;
            }
            QPushButton#logout:hover {
                background-color: #da190b;
            }
        """)

        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(20, 20, 20, 20)

        self.label = QLabel("=== MENÚ CLIENTE ===")
        self.label.setAlignment(Qt.AlignCenter)

        # Crear un layout horizontal para los botones principales
        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)

        self.btn_view_products = QPushButton("Ver productos disponibles")
        self.btn_view_products.setIcon(QIcon("icons/view.png"))  
        self.btn_view_products.clicked.connect(self.view_products)

        self.btn_make_purchase = QPushButton("Realizar compra")
        self.btn_make_purchase.setIcon(QIcon("icons/cart.png"))
        self.btn_make_purchase.clicked.connect(self.make_purchase)

        button_layout.addWidget(self.btn_view_products)
        button_layout.addWidget(self.btn_make_purchase)

        self.btn_logout = QPushButton("Cerrar Sesión")
        self.btn_logout.setObjectName("logout")  # Para aplicar estilo específico
        self.btn_logout.clicked.connect(self.logout)

        layout.addWidget(self.label)
        layout.addLayout(button_layout)
        layout.addStretch()  # Espaciador para empujar el botón de logout abajo
        layout.addWidget(self.btn_logout)

        self.setLayout(layout)

    def view_products(self):
        productos = self.gestor_inventario.listar_productos()
        if not productos:
            QMessageBox.information(self, "Productos", "No hay productos disponibles.")
        else:
            msg = "\n".join([f"{p.codigo} | {p.nombre} | Stock: {p.stock_actual} | Precio: {p.precio_venta}" for p in productos])
            QMessageBox.information(self, "Productos Disponibles", msg)

    def make_purchase(self):
        dialog = PurchaseDialog(self.gestor_inventario, self.gestor_ventas, self.usuario)
        dialog.exec_()

    def logout(self):
        self.logout_signal.emit()
        self.close()

class PurchaseDialog(QDialog):
    def __init__(self, gestor_inventario, gestor_ventas, usuario):
        super().__init__()
        self.gestor_inventario = gestor_inventario
        self.gestor_ventas = gestor_ventas
        self.usuario = usuario
        self.venta = None
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Realizar Compra")
        layout = QVBoxLayout()

        self.label = QLabel("Compra como cliente registrado.")

        self.btn_create_purchase = QPushButton("Crear Compra")
        self.btn_create_purchase.clicked.connect(self.create_purchase)
        layout.addWidget(self.btn_create_purchase)

        self.btn_add_product = QPushButton("Agregar Producto")
        self.btn_add_product.clicked.connect(self.add_product)
        self.btn_add_product.setEnabled(False)
        layout.addWidget(self.btn_add_product)

        self.btn_finish_purchase = QPushButton("Finalizar Compra")
        self.btn_finish_purchase.clicked.connect(self.finish_purchase)
        self.btn_finish_purchase.setEnabled(False)
        layout.addWidget(self.btn_finish_purchase)

        self.setLayout(layout)

    def create_purchase(self):
        from src.modelos.cliente import Cliente
        cliente = Cliente(self.usuario.nombre_usuario, "SIN-DOC")
        self.venta = self.gestor_ventas.crear_venta(cliente, self.usuario)
        QMessageBox.information(self, "Compra Creada", f"Compra creada (ID: {self.venta.id_venta}).")
        self.btn_add_product.setEnabled(True)
        self.btn_finish_purchase.setEnabled(True)

    def add_product(self):
        if not self.venta:
            return
        codigo, ok1 = QInputDialog.getText(self, "Agregar Producto", "Código del producto:")
        if ok1:
            cantidad, ok2 = QInputDialog.getInt(self, "Agregar Producto", "Cantidad:")
            if ok2:
                try:
                    self.gestor_ventas.agregar_item_a_venta(self.venta, codigo, cantidad)
                    QMessageBox.information(self, "Éxito", "Producto agregado a la compra.")
                except ValueError as e:
                    QMessageBox.warning(self, "Error", str(e))

    def finish_purchase(self):
        if not self.venta or not self.venta.detalles:
            QMessageBox.warning(self, "Error", "No se agregaron productos.")
            return
        total = self.gestor_ventas.confirmar_venta(self.venta)
        QMessageBox.information(self, "Compra Confirmada", f"Compra confirmada. Total: {total:.2f}")
        self.close()