class Usuario:
    def __init__(self, nombre_usuario: str, password: str, rol: str):
        self.nombre_usuario = nombre_usuario
        self.password = password
        self.rol = rol.upper()

    def es_admin(self) -> bool:
        return self.rol == "ADMIN"

    def __repr__(self) -> str:
        return f"Usuario({self.nombre_usuario!r}, rol={self.rol!r})"


class Administrador(Usuario):
    def __init__(self, nombre_usuario: str, password: str):
        super().__init__(nombre_usuario, password, rol="ADMIN")

    def verificar_permisos(self) -> str:
        return "Permisos: control total del sistema."


class Vendedor(Usuario):
    def __init__(self, nombre_usuario: str, password: str):
        super().__init__(nombre_usuario, password, rol="VENDEDOR")

    def verificar_permisos(self) -> str:
        return "Permisos: gestión de ventas y consulta de inventario."
