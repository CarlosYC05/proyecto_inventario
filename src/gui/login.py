from PyQt5.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox, QFrame, QGraphicsDropShadowEffect
from PyQt5.QtCore import pyqtSignal, Qt
from PyQt5.QtGui import QColor

class LoginWindow(QWidget):
    login_successful = pyqtSignal(object)  # Emite el usuario autenticado

    def __init__(self, gestor_usuarios):
        super().__init__()
        self.gestor_usuarios = gestor_usuarios
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Acceso al Sistema")
        self.setGeometry(0, 0, 400, 550) # Ventana más alta para que respire
        
        # Centrar la ventana en la pantalla 
        qr = self.frameGeometry()
        cp = self.screen().availableGeometry().center()
        qr.moveCenter(cp)
        self.move(qr.topLeft())

        # Estilos Específicos para el Login 
        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
                color: white;
                font-family: 'Segoe UI', sans-serif;
            }
            
            /* Título */
            QLabel#Titulo {
                font-size: 28px;
                font-weight: bold;
                color: #ffffff;
                margin-bottom: 5px;
            }
            
            QLabel#Subtitulo {
                font-size: 14px;
                color: #aaaaaa;
                margin-bottom: 20px;
            }

            /* Inputs (Campos de texto) */
            QLineEdit {
                background-color: #2b2b2b;
                border: 2px solid #3e3e3e;
                border-radius: 8px;
                padding: 12px;
                font-size: 14px;
                color: white;
                selection-background-color: #0d6efd;
            }
            QLineEdit:focus {
                border: 2px solid #0d6efd; /* Borde azul al seleccionar */
                background-color: #333333;
            }

            /* Botón Principal (Login) */
            QPushButton#BtnLogin {
                background-color: #0d6efd;
                color: white;
                font-weight: bold;
                border-radius: 8px;
                padding: 12px;
                font-size: 16px;
            }
            QPushButton#BtnLogin:hover {
                background-color: #0b5ed7;
            }
            QPushButton#BtnLogin:pressed {
                background-color: #094cb5;
            }

            /* Botón Salir (Estilo texto/minimalista) */
            QPushButton#BtnExit {
                background-color: transparent;
                color: #888888;
                border: 1px solid #444444;
                border-radius: 8px;
                padding: 8px;
                font-size: 13px;
            }
            QPushButton#BtnExit:hover {
                background-color: #2b2b2b;
                color: #ffffff;
                border: 1px solid #ffffff;
            }
        """)

        # Layout Principal
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(50, 50, 50, 50) # Márgenes amplios
        main_layout.setSpacing(20)
        main_layout.setAlignment(Qt.AlignCenter)

        # --- Elementos de la Interfaz ---

        # 1. Encabezado
        self.lbl_title = QLabel("Bienvenido")
        self.lbl_title.setObjectName("Titulo")
        self.lbl_title.setAlignment(Qt.AlignCenter)
        
        self.lbl_subtitle = QLabel("Inicie sesión para continuar")
        self.lbl_subtitle.setObjectName("Subtitulo")
        self.lbl_subtitle.setAlignment(Qt.AlignCenter)

        # 2. Campos de Entrada
        self.input_username = QLineEdit()
        self.input_username.setPlaceholderText("Usuario") # Texto fantasma
        self.input_username.setAlignment(Qt.AlignCenter)

        self.input_password = QLineEdit()
        self.input_password.setPlaceholderText("Contraseña") # Texto fantasma
        self.input_password.setEchoMode(QLineEdit.Password)
        self.input_password.setAlignment(Qt.AlignCenter)
        # Permitir login al dar Enter en la contraseña
        self.input_password.returnPressed.connect(self.attempt_login) 

        # 3. Botones
        self.btn_login = QPushButton("INGRESAR")
        self.btn_login.setObjectName("BtnLogin")
        self.btn_login.setCursor(Qt.PointingHandCursor)
        self.btn_login.clicked.connect(self.attempt_login)

        self.btn_exit = QPushButton("Salir de la aplicación")
        self.btn_exit.setObjectName("BtnExit")
        self.btn_exit.setCursor(Qt.PointingHandCursor)
        self.btn_exit.clicked.connect(self.close)

        # --- Agregar widgets al layout ---
        main_layout.addWidget(self.lbl_title)
        main_layout.addWidget(self.lbl_subtitle)
        
        # Espaciador pequeño
        main_layout.addSpacing(10)
        
        main_layout.addWidget(self.input_username)
        main_layout.addWidget(self.input_password)
        
        # Espaciador para separar botones de inputs
        main_layout.addSpacing(20)
        
        main_layout.addWidget(self.btn_login)
        main_layout.addWidget(self.btn_exit)

        self.setLayout(main_layout)

    def attempt_login(self):
        username = self.input_username.text().strip()
        password = self.input_password.text()

        # Validación simple de campos vacíos
        if not username or not password:
            QMessageBox.warning(self, "Atención", "Por favor ingrese usuario y contraseña.")
            return

        usuario = self.gestor_usuarios.autenticar(username, password)
        if usuario:
            self.login_successful.emit(usuario)
            self.close()
        else:
            QMessageBox.warning(self, "Error de Acceso", "Credenciales incorrectas.\nVerifique e intente nuevamente.")
            self.input_password.clear()
            self.input_password.setFocus()