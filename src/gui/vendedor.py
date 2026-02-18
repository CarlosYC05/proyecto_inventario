from PyQt5.QtWidgets import (QWidget, QLabel, QPushButton, QVBoxLayout, QInputDialog, 
                             QMessageBox, QDialog, QFormLayout, QLineEdit, QHBoxLayout, 
                             QGroupBox, QTableWidget, QTableWidgetItem, QHeaderView, QFrame, QSpinBox)
from PyQt5.QtCore import pyqtSignal, Qt

class VendedorMenu(QWidget):
    logout_signal = pyqtSignal()

    def __init__(self, gestor_inventario, gestor_ventas, usuario):
        super().__init__()
        self.gestor_inventario = gestor_inventario
        self.gestor_ventas = gestor_ventas
        self.usuario = usuario
        self.init_ui()

    def init_ui(self):
        # Usamos getattr para mayor seguridad con el nombre de usuario
        nombre_usuario = getattr(self.usuario, 'nombre_usuario', getattr(self.usuario, 'nombre', 'Vendedor'))
        
        self.setWindowTitle(f"Terminal de Ventas - {nombre_usuario}")
        self.setGeometry(200, 200, 600, 450)

        # --- ESTILO GLOBAL (Dark POS) ---
        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
                color: white;
                font-family: 'Segoe UI', sans-serif;
            }
            QPushButton {
                background-color: #2b2b2b;
                border: 2px solid #3e3e3e;
                border-radius: 10px;
                padding: 15px;
                font-size: 16px;
                text-align: left;
                color: #e0e0e0;
            }
            QPushButton:hover {
                background-color: #333;
                border: 2px solid #0d6efd;
            }
            QPushButton#BtnVenta {
                background-color: #0f5132; /* Verde oscuro */
                border: 2px solid #198754;
                font-size: 20px;
                font-weight: bold;
                color: white;
                text-align: center;
            }
            QPushButton#BtnVenta:hover {
                background-color: #157347;
            }
            QPushButton#BtnLogout {
                background-color: #3e2020;
                border: 1px solid #d9534f;
                font-size: 14px;
                text-align: center;
                color: #ffcccc;
            }
            QPushButton#BtnLogout:hover {
                background-color: #d9534f;
                color: white;
            }
        """)

        layout = QVBoxLayout()
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)

        # Encabezado
        header_layout = QVBoxLayout()
        lbl_titulo = QLabel(f"Bienvenido, {nombre_usuario}")
        lbl_titulo.setStyleSheet("font-size: 24px; font-weight: bold; color: #0d6efd;")
        lbl_rol = QLabel("Perfil: VENDEDOR")
        lbl_rol.setStyleSheet("font-size: 14px; color: #aaaaaa;")
        header_layout.addWidget(lbl_titulo)
        header_layout.addWidget(lbl_rol)
        layout.addLayout(header_layout)

        # Separador
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        line.setStyleSheet("background-color: #444;")
        layout.addWidget(line)

        # Botones Principales
        self.btn_new_sale = QPushButton("🛒  REGISTRAR NUEVA VENTA")
        self.btn_new_sale.setObjectName("BtnVenta")
        self.btn_new_sale.setCursor(Qt.PointingHandCursor)
        self.btn_new_sale.clicked.connect(self.new_sale)

        self.btn_list_products = QPushButton("🔍  Consultar Catálogo de Productos")
        self.btn_list_products.setCursor(Qt.PointingHandCursor)
        self.btn_list_products.clicked.connect(self.list_products)

        layout.addWidget(self.btn_new_sale)
        layout.addWidget(self.btn_list_products)
        
        layout.addStretch() 

        self.btn_logout = QPushButton("Cerrar Sesión")
        self.btn_logout.setObjectName("BtnLogout")
        self.btn_logout.setCursor(Qt.PointingHandCursor)
        self.btn_logout.clicked.connect(self.logout)
        layout.addWidget(self.btn_logout)

        self.setLayout(layout)

    def new_sale(self):
        dialog = SaleDialog(self.gestor_inventario, self.gestor_ventas, self.usuario)
        dialog.exec_()

    def list_products(self):
        productos = self.gestor_inventario.listar_productos()
        if not productos:
            QMessageBox.information(self, "Catálogo", "No hay productos registrados.")
        else:
            msg = "CATÁLOGO DE PRODUCTOS\n" + "-"*40 + "\n"
            msg += "\n".join([f"{p.codigo} | {p.nombre}\n   Precio: ${p.precio_venta} | Disp: {p.stock_actual}" for p in productos])
            QMessageBox.information(self, "Lista de Productos", msg)

    def logout(self):
        self.logout_signal.emit()
        self.close()

# --- CLASE DEL DIÁLOGO DE VENTA (POS) ---

class SaleDialog(QDialog):
    def __init__(self, gestor_inventario, gestor_ventas, usuario):
        super().__init__()
        self.gestor_inventario = gestor_inventario
        self.gestor_ventas = gestor_ventas
        self.usuario = usuario
        self.venta = None
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Nueva Venta")
        self.setGeometry(100, 100, 900, 600) 

        # Estilos específicos para la venta
        self.setStyleSheet("""
            QDialog { background-color: #1e1e1e; color: white; }
            QGroupBox { 
                border: 1px solid #444; 
                border-radius: 6px; 
                margin-top: 10px; 
                font-weight: bold;
                color: #0d6efd;
            }
            QGroupBox::title { subcontrol-origin: margin; left: 10px; padding: 0 5px; }
            QLineEdit { 
                background-color: #2b2b2b; padding: 8px; border: 1px solid #555; 
                color: white; border-radius: 4px;
            }
            QTableWidget {
                background-color: #2b2b2b; gridline-color: #444; color: white; border: none;
            }
            QHeaderView::section {
                background-color: #333; color: white; padding: 5px; border: 1px solid #444;
            }
            QLabel#TotalLabel {
                font-size: 24px; font-weight: bold; color: #198754;
            }
        """)

        main_layout = QVBoxLayout()

        # --- SECCIÓN 1: DATOS DEL CLIENTE ---
        group_cliente = QGroupBox("1. Datos del Cliente")
        layout_cliente = QHBoxLayout()
        
        self.input_nombre = QLineEdit()
        self.input_nombre.setPlaceholderText("Nombre Completo")
        
        self.input_documento = QLineEdit()
        self.input_documento.setPlaceholderText("DNI / RUC")
        
        self.btn_start_sale = QPushButton("Iniciar Ticket")
        self.btn_start_sale.setStyleSheet("background-color: #0d6efd; color: white; padding: 8px; font-weight: bold;")
        self.btn_start_sale.clicked.connect(self.create_sale)

        layout_cliente.addWidget(QLabel("Nombre:"))
        layout_cliente.addWidget(self.input_nombre)
        layout_cliente.addWidget(QLabel("Doc:"))
        layout_cliente.addWidget(self.input_documento)
        layout_cliente.addWidget(self.btn_start_sale)
        
        group_cliente.setLayout(layout_cliente)
        main_layout.addWidget(group_cliente)

        # --- SECCIÓN 2: DETALLE DE VENTA (TABLA) ---
        group_detalle = QGroupBox("2. Detalle de Productos")
        layout_detalle = QVBoxLayout()

        # Tabla
        self.table_products = QTableWidget()
        self.table_products.setColumnCount(5)
        self.table_products.setHorizontalHeaderLabels(["Código", "Producto", "Precio Unit.", "Cant.", "Subtotal"])
        self.table_products.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table_products.verticalHeader().setVisible(False)
        layout_detalle.addWidget(self.table_products)

        # Botones de Acción (Agregar)
        action_layout = QHBoxLayout()
        self.btn_add_product = QPushButton("➕ Agregar Producto")
        self.btn_add_product.setStyleSheet("background-color: #444; color: white; padding: 10px;")
        self.btn_add_product.clicked.connect(self.add_product)
        self.btn_add_product.setEnabled(False) 
        
        action_layout.addWidget(self.btn_add_product)
        action_layout.addStretch()
        
        layout_detalle.addLayout(action_layout)
        group_detalle.setLayout(layout_detalle)
        main_layout.addWidget(group_detalle)

        # --- SECCIÓN 3: TOTALES Y FINALIZAR ---
        footer_layout = QHBoxLayout()
        
        self.lbl_total_text = QLabel("TOTAL A PAGAR:")
        self.lbl_total_text.setStyleSheet("font-size: 18px; color: #aaa;")
        
        self.lbl_total_amount = QLabel("$ 0.00")
        self.lbl_total_amount.setObjectName("TotalLabel")

        self.btn_finish_sale = QPushButton("✅ FINALIZAR VENTA")
        self.btn_finish_sale.setStyleSheet("""
            QPushButton { background-color: #198754; color: white; font-size: 16px; padding: 15px; font-weight: bold; border-radius: 8px; }
            QPushButton:disabled { background-color: #555; color: #888; }
        """)
        self.btn_finish_sale.clicked.connect(self.finish_sale)
        self.btn_finish_sale.setEnabled(False)

        footer_layout.addStretch()
        footer_layout.addWidget(self.lbl_total_text)
        footer_layout.addWidget(self.lbl_total_amount)
        footer_layout.addSpacing(20)
        footer_layout.addWidget(self.btn_finish_sale)

        main_layout.addLayout(footer_layout)

        self.setLayout(main_layout)

    def mostrar_dialogo_custom(self, titulo, etiqueta, modo="texto"):
        """ Crea un QInputDialog manualmente para poder aplicar estilos oscuros correctamente """
        dialog = QInputDialog(self)
        dialog.setWindowTitle(titulo)
        dialog.setLabelText(etiqueta)
        
        dialog.setStyleSheet("""
            QDialog { background-color: #2b2b2b; color: white; }
            QLabel { color: white; font-size: 16px; font-weight: bold; }
            QLineEdit, QSpinBox { 
                background-color: #444; color: white; border: 2px solid #555; border-radius: 4px; padding: 5px;
            }
            QPushButton { 
                background-color: #0d6efd; color: white; border-radius: 4px; padding: 6px 15px;
            }
            QPushButton:hover { background-color: #0b5ed7; }
        """)

        if modo == "texto":
            dialog.setInputMode(QInputDialog.TextInput)
            ok = dialog.exec_()
            return dialog.textValue() if ok else None
        elif modo == "numero":
            dialog.setInputMode(QInputDialog.IntInput)
            dialog.setIntRange(1, 1000)
            dialog.setIntValue(1)
            ok = dialog.exec_()
            return dialog.intValue() if ok else None
        return None

    def create_sale(self):
        nombre = self.input_nombre.text().strip()
        documento = self.input_documento.text().strip()
        
        if not nombre or not documento:
            QMessageBox.warning(self, "Atención", "Debe ingresar Nombre y Documento del cliente.")
            return

        from src.modelos.cliente import Cliente
        cliente = Cliente(nombre, documento)
        
        self.venta = self.gestor_ventas.crear_venta(cliente, self.usuario)
        
        self.input_nombre.setEnabled(False)
        self.input_documento.setEnabled(False)
        self.btn_start_sale.setEnabled(False)
        self.btn_start_sale.setText(f"Ticket #{self.venta.id_venta}")
        self.btn_start_sale.setStyleSheet("background-color: #2b2b2b; color: #0d6efd; border: 1px solid #0d6efd;")
        
        self.btn_add_product.setEnabled(True)
        self.btn_finish_sale.setEnabled(True)
        
        QMessageBox.information(self, "Ticket Abierto", f"Venta iniciada. Agregue productos.")

    def add_product(self):
        if not self.venta:
            return
        
        # USAMOS EL MÉTODO PERSONALIZADO EN LUGAR DE QInputDialog.getText DIRECTAMENTE
        codigo = self.mostrar_dialogo_custom("Agregar Producto", "Escanee o ingrese CÓDIGO:", modo="texto")
        
        if codigo:
            cantidad = self.mostrar_dialogo_custom("Cantidad", "Unidades a vender:", modo="numero")
            
            if cantidad:
                try:
                    self.gestor_ventas.agregar_item_a_venta(self.venta, codigo, cantidad)
                    self.update_table_ui() 
                except ValueError as e:
                    QMessageBox.warning(self, "Error", str(e))

    def update_table_ui(self):
        if not self.venta or not self.venta.detalles:
            return

        self.table_products.setRowCount(0) 
        total_acumulado = 0.0

        for detalle in self.venta.detalles:
            row_idx = self.table_products.rowCount()
            self.table_products.insertRow(row_idx)
            
            prod_nombre = detalle.producto.nombre
            prod_codigo = detalle.producto.codigo
            precio = detalle.producto.precio_venta
            cant = detalle.cantidad
            subtotal = detalle.subtotal
            
            total_acumulado += subtotal

            self.table_products.setItem(row_idx, 0, QTableWidgetItem(str(prod_codigo)))
            self.table_products.setItem(row_idx, 1, QTableWidgetItem(str(prod_nombre)))
            self.table_products.setItem(row_idx, 2, QTableWidgetItem(f"${precio:.2f}"))
            self.table_products.setItem(row_idx, 3, QTableWidgetItem(str(cant)))
            self.table_products.setItem(row_idx, 4, QTableWidgetItem(f"${subtotal:.2f}"))

        self.lbl_total_amount.setText(f"$ {total_acumulado:.2f}")

    def finish_sale(self):
        if not self.venta or not self.venta.detalles:
            QMessageBox.warning(self, "Error", "El carrito está vacío.")
            return
            
        total = self.gestor_ventas.confirmar_venta(self.venta)
        QMessageBox.information(self, "¡Venta Exitosa!", f"Venta registrada correctamente.\n\nTOTAL COBRADO: ${total:.2f}")
        self.close()