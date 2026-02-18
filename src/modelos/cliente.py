class Cliente:
    def __init__(self, nombre: str, documento: str, email: str | None = None, telefono: str | None = None):
        self.nombre = nombre
        self.documento = documento
        self.email = email
        self.telefono = telefono

    def __repr__(self) -> str:
        return f"Cliente(nombre={self.nombre!r}, documento={self.documento!r})"
