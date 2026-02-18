from PyQt5.QtWidgets import (QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, 
                             QLineEdit, QMessageBox, QFormLayout, QDialog, 
                             QInputDialog, QGridLayout, QFrame)
from PyQt5.QtCore import pyqtSignal, Qt, QSize

class AdminMenu(QWidget):
    logout_signal = pyqtSignal()

    def __init__(self, gestor_inventario):
        super().__init__()
        self.gestor_inventario = gestor_inventario
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Panel de Administrador")
        self.setGeometry(200, 200, 800, 600) # Ventana más amplia

        # --- ESTILO DARK MODERN ---
        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
                color: #ffffff;
                font-family: 'Segoe UI', sans-serif;
            }
            QLabel#Titulo {
                font-size: 26px;
                font-weight: bold;
                color: #ffffff;
                padding-bottom: 10px;
            }
            QLabel#Subtitulo {
                font-size: 14px;
                color: #aaaaaa;
                margin-bottom: 10px;
            }
            /* Botones del Dashboard (Tiles) */
            QPushButton {
                background-color: #2b2b2b;
                border: 2px solid #3e3e3e;
                border-radius: 12px;
                color: white;
                font-size: 15px;
                padding: 15px;
                text-align: left;
            }
            QPushButton:hover {
                background-color: #3e3e3e;
                border: 2px solid #0d6efd; /* Borde azul al pasar mouse */
            }
            QPushButton:pressed {
                background-color: #555;
            }
            /* Botón de Salida */
            QPushButton#BtnLogout {
                background-color: #3e2020;
                border: 1px solid #d9534f;
                color: #ffcccc;
                text-align: center;
            }
            QPushButton#BtnLogout:hover {
                background-color: #d9534f;
                color: white;
            }
        """)

        # Layout Principal
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(20)

        # 1. Encabezado
        header_layout = QVBoxLayout()
        lbl_titulo = QLabel("Panel de Control")
        lbl_titulo.setObjectName("Titulo")
        lbl_subtitulo = QLabel("Gestión de Inventario y Productos")
        lbl_subtitulo.setObjectName("Subtitulo")
        
        header_layout.addWidget(lbl_titulo)
        header_layout.addWidget(lbl_subtitulo)
        main_layout.addLayout(header_layout)

        # 2. Grid de Botones (Dashboard)
        grid_layout = QGridLayout()
        grid_layout.setSpacing(15)

        # Definir botones con Emojis como iconos
        self.btn_register_product = QPushButton("📦  Registrar Nuevo Producto")
        self.btn_list_products = QPushButton("📋  Listar Catálogo")
        self.btn_edit_product = QPushButton("✏️  Editar Producto")
        self.btn_delete_product = QPushButton("🗑️  Eliminar Producto")
        
        self.btn_register_entry = QPushButton("📥  Registrar Entrada Stock")
        self.btn_register_exit = QPushButton("📤  Registrar Salida Stock")
        
        self.btn_list_low_stock = QPushButton("⚠️  Ver Stock Bajo (Alerta)")
        # Estilo especial para alerta
        self.btn_list_low_stock.setStyleSheet("color: #ffcc00; font-weight: bold;") 

        # Colocar en la rejilla (Widget, Fila, Columna)
        # Fila 0: Gestión Básica
        grid_layout.addWidget(self.btn_register_product, 0, 0)
        grid_layout.addWidget(self.btn_list_products, 0, 1)

        # Fila 1: Edición
        grid_layout.addWidget(self.btn_edit_product, 1, 0)
        grid_layout.addWidget(self.btn_delete_product, 1, 1)

        # Fila 2: Movimientos
        grid_layout.addWidget(self.btn_register_entry, 2, 0)
        grid_layout.addWidget(self.btn_register_exit, 2, 1)

        # Fila 3: Alertas (Ocupa 2 columnas)
        grid_layout.addWidget(self.btn_list_low_stock, 3, 0, 1, 2)

        main_layout.addLayout(grid_layout)

        # Espaciador flexible
        main_layout.addStretch()

        # Botón Salir
        self.btn_logout = QPushButton("Cerrar Sesión")
        self.btn_logout.setObjectName("BtnLogout")
        self.btn_logout.setCursor(Qt.PointingHandCursor)
        self.btn_logout.clicked.connect(self.logout)
        main_layout.addWidget(self.btn_logout)

        self.setLayout(main_layout)

        # Conexiones
        self.btn_register_product.clicked.connect(self.register_product)
        self.btn_list_products.clicked.connect(self.list_products)
        self.btn_edit_product.clicked.connect(self.edit_product)
        self.btn_delete_product.clicked.connect(self.delete_product)
        self.btn_register_entry.clicked.connect(self.register_entry)
        self.btn_register_exit.clicked.connect(self.register_exit)
        self.btn_list_low_stock.clicked.connect(self.list_low_stock)

    # --- MÉTODOS LÓGICOS (Igual que antes, solo lógica visual en diálogos) ---

    def register_product(self):
        dialog = ProductDialog(self.gestor_inventario, "register")
        dialog.exec_()

    def list_products(self):
        productos = self.gestor_inventario.listar_productos()
        if not productos:
            QMessageBox.information(self, "Productos", "No hay productos registrados.")
        else:
            # Formateo mejorado del string
            msg = "CÓDIGO | NOMBRE | STOCK | PRECIO\n" + "-"*40 + "\n"
            msg += "\n".join([f"{p.codigo}  |  {p.nombre}  |  {p.stock_actual} un.  |  ${p.precio_venta}" for p in productos])
            QMessageBox.information(self, "Inventario Actual", msg)

    def edit_product(self):
        dialog = ProductDialog(self.gestor_inventario, "edit")
        dialog.exec_()

    def delete_product(self):
        # Nota: Los QInputDialog usan el tema del sistema, para cambiarlos habría que hacer una clase propia,
        # pero por ahora funcionan bien.
        codigo, ok = QInputDialog.getText(self, "Eliminar Producto", "Ingrese el CÓDIGO del producto a eliminar:")
        if ok and codigo:
            try:
                self.gestor_inventario.eliminar_producto(codigo)
                QMessageBox.information(self, "Éxito", "Producto eliminado correctamente.")
            except ValueError as e:
                QMessageBox.warning(self, "Error", str(e))

    def register_entry(self):
        codigo, ok1 = QInputDialog.getText(self, "Entrada de Stock", "Código del producto:")
        if ok1 and codigo:
            cantidad, ok2 = QInputDialog.getInt(self, "Entrada de Stock", "Cantidad a ingresar:")
            if ok2:
                try:
                    self.gestor_inventario.registrar_entrada(codigo, cantidad)
                    QMessageBox.information(self, "Éxito", f"Se ingresaron {cantidad} unidades.")
                except ValueError as e:
                    QMessageBox.warning(self, "Error", str(e))

    def register_exit(self):
        codigo, ok1 = QInputDialog.getText(self, "Salida de Stock", "Código del producto:")
        if ok1 and codigo:
            cantidad, ok2 = QInputDialog.getInt(self, "Salida de Stock", "Cantidad a retirar:")
            if ok2:
                try:
                    self.gestor_inventario.registrar_salida(codigo, cantidad)
                    QMessageBox.information(self, "Éxito", f"Se retiraron {cantidad} unidades.")
                except ValueError as e:
                    QMessageBox.warning(self, "Error", str(e))

    def list_low_stock(self):
        productos = self.gestor_inventario.listar_bajo_minimo()
        if not productos:
            QMessageBox.information(self, "Todo en Orden", "No hay productos con stock crítico.")
        else:
            msg = "⚠️ PRODUCTOS CON STOCK BAJO ⚠️\n\n"
            msg += "\n".join([f"• {p.nombre} (ID: {p.codigo})\n   Stock: {p.stock_actual} / Mínimo: {p.stock_minimo}" for p in productos])
            QMessageBox.warning(self, "Alerta de Stock", msg)

    def logout(self):
        self.logout_signal.emit()
        self.close()


class ProductDialog(QDialog):
    def __init__(self, gestor_inventario, mode):
        super().__init__()
        self.gestor_inventario = gestor_inventario
        self.mode = mode
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Gestión de Producto")
        self.setFixedSize(400, 500)
        
        # Estilo específico para el formulario
        self.setStyleSheet("""
            QDialog { background-color: #1e1e1e; color: white; }
            QLabel { color: #cccccc; font-size: 14px; font-weight: bold; }
            QLineEdit { 
                background-color: #2b2b2b; border: 1px solid #555; 
                border-radius: 4px; padding: 6px; color: white; 
            }
            QLineEdit:focus { border: 1px solid #0d6efd; }
            QPushButton { 
                background-color: #0d6efd; color: white; padding: 10px; 
                border-radius: 4px; font-weight: bold; 
            }
            QPushButton:hover { background-color: #0b5ed7; }
        """)

        layout = QFormLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(30, 30, 30, 30)

        # Título interno
        title = "Nuevo Producto" if self.mode == "register" else "Editar Producto"
        lbl_title = QLabel(title)
        lbl_title.setStyleSheet("font-size: 20px; color: #0d6efd; margin-bottom: 10px;")
        layout.addRow(lbl_title)

        self.input_codigo = QLineEdit()
        self.input_nombre = QLineEdit()
        self.input_precio_compra = QLineEdit()
        self.input_precio_venta = QLineEdit()
        self.input_stock_inicial = QLineEdit()
        self.input_stock_minimo = QLineEdit()
        self.input_categoria = QLineEdit()

        # Placeholders
        self.input_codigo.setPlaceholderText("Ej: P001")
        self.input_nombre.setPlaceholderText("Ej: Jean Paul Gaultier...")
        
        layout.addRow("Código:", self.input_codigo)
        layout.addRow("Nombre:", self.input_nombre)
        layout.addRow("Precio Compra:", self.input_precio_compra)
        layout.addRow("Precio Venta:", self.input_precio_venta)
        
        if self.mode == "register":
            layout.addRow("Stock Inicial:", self.input_stock_inicial)
        else:
            lbl_stock = QLabel("Stock Actual (Solo lectura):")
            self.input_stock_inicial.setPlaceholderText("Se modifica en Entradas/Salidas")
            self.input_stock_inicial.setEnabled(False) 
            layout.addRow("Stock Actual:", self.input_stock_inicial)

        layout.addRow("Stock Mínimo:", self.input_stock_minimo)
        layout.addRow("Categoría:", self.input_categoria)

        self.btn_save = QPushButton("GUARDAR DATOS")
        self.btn_save.setCursor(Qt.PointingHandCursor)
        self.btn_save.clicked.connect(self.save)
        
        layout.addRow("", self.btn_save) # Espacio vacío a la izquierda

        self.setLayout(layout)

        # Lógica de carga para editar
        if self.mode == "edit":
            codigo, ok = QInputDialog.getText(self, "Editar Producto", "Ingrese Código del producto a editar:")
            if ok and codigo:
                producto = self.gestor_inventario.obtener_producto(codigo)
                if producto:
                    self.input_codigo.setText(producto.codigo)
                    self.input_codigo.setEnabled(False) # No se debe editar el ID
                    self.input_nombre.setText(producto.nombre)
                    self.input_precio_compra.setText(str(producto.precio_compra))
                    self.input_precio_venta.setText(str(producto.precio_venta))
                    self.input_stock_inicial.setText(str(producto.stock_actual))
                    self.input_stock_minimo.setText(str(producto.stock_minimo))
                    self.input_categoria.setText(producto.categoria or "")
                else:
                    QMessageBox.warning(self, "Error", "Producto no encontrado.")
                    # Usamos un timer para cerrar porque no se puede cerrar en __init__ directamente
                    from PyQt5.QtCore import QTimer
                    QTimer.singleShot(0, self.close)
            else:
                from PyQt5.QtCore import QTimer
                QTimer.singleShot(0, self.close)

    def save(self):
        try:
            codigo = self.input_codigo.text().strip()
            nombre = self.input_nombre.text()
            
            if not codigo or not nombre:
                QMessageBox.warning(self, "Faltan datos", "El código y nombre son obligatorios.")
                return

            precio_compra = float(self.input_precio_compra.text())
            precio_venta = float(self.input_precio_venta.text())
            
            # Stock minimo default a 0 si está vacío
            s_min = self.input_stock_minimo.text()
            stock_minimo = int(s_min) if s_min else 0
            
            categoria = self.input_categoria.text().strip() or None

            if self.mode == "register":
                stock_inicial = int(self.input_stock_inicial.text())
                
                if self.gestor_inventario.obtener_producto(codigo):
                    QMessageBox.warning(self, "Error", "Ya existe un producto con ese código.")
                    return
                
                self.gestor_inventario.registrar_producto(
                    codigo, nombre, precio_compra, precio_venta, 
                    stock_inicial, stock_minimo, categoria
                )
                QMessageBox.information(self, "Éxito", "Producto registrado correctamente.")
            
            elif self.mode == "edit":
                # Nota: Update no suele cambiar stock actual directamente, solo atributos
                self.gestor_inventario.actualizar_producto(
                    codigo, nombre=nombre, precio_compra=precio_compra, 
                    precio_venta=precio_venta, stock_minimo=stock_minimo, 
                    categoria=categoria
                )
                QMessageBox.information(self, "Éxito", "Producto actualizado correctamente.")
            
            self.close()
        except ValueError:
            QMessageBox.warning(self, "Error de Formato", "Asegúrese de ingresar números válidos en precios y stock.")
        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))