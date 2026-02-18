class Categoria:
    def __init__(self, nombre: str, descripcion: str = ""):
        self.nombre = nombre
        self.descripcion = descripcion

    def __repr__(self) -> str:
        return f"Categoria({self.nombre!r})"
