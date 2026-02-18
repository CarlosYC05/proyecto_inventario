class Producto:
    """
    Representa un producto dentro del sistema de inventario.
    Aplica encapsulamiento para proteger la integridad de los datos de stock y precios.
    """
    def __init__(self, codigo: str, nombre: str, precio_compra: float, precio_venta: float,
                 stock_actual: int = 0, stock_minimo: int = 0, categoria: str | None = None):
        self.__codigo = codigo
        self.__nombre = nombre
        self.__precio_compra = float(precio_compra)
        self.__precio_venta = float(precio_venta)
        self.__stock_actual = int(stock_actual)
        self.__stock_minimo = int(stock_minimo)
        self.__categoria = categoria

    # --- GETTERS (Propiedades) ---
    # Esto permite leer los datos pero protege los atributos privados
    @property
    def codigo(self): return self.__codigo

    @property
    def nombre(self): return self.__nombre

    @property
    def precio_compra(self): return self.__precio_compra

    @property
    def precio_venta(self): return self.__precio_venta

    @property
    def stock_actual(self): return self.__stock_actual

    @property
    def stock_minimo(self): return self.__stock_minimo

    @property
    def categoria(self): return self.__categoria

    # --- SETTERS (Para permitir edición controlada en el menú Admin) ---
    @nombre.setter
    def nombre(self, valor): self.__nombre = valor

    @precio_venta.setter
    def precio_venta(self, valor):
        if valor < 0: raise ValueError("El precio no puede ser negativo.")
        self.__precio_venta = float(valor)

    # --- MÉTODOS DE LÓGICA DE NEGOCIO ---

    def aumentar_stock(self, cantidad: int) -> None:
        """Incrementa el stock disponible tras una compra o entrada."""
        if cantidad < 0:
            raise ValueError("La cantidad a aumentar debe ser positiva.")
        self.__stock_actual += cantidad

    def disminuir_stock(self, cantidad: int) -> None:
        """Reduce el stock tras una venta. Lanza excepción si no hay suficiente."""
        if cantidad < 0:
            raise ValueError("La cantidad a disminuir debe ser positiva.")
        if cantidad > self.__stock_actual:
            raise ValueError(f"Stock insuficiente para {self.__nombre}. Disponible: {self.__stock_actual}")
        self.__stock_actual -= cantidad

    def esta_bajo_minimo(self) -> bool:
        """Verifica si el stock actual es menor al límite de alerta."""
        return self.__stock_actual < self.__stock_minimo

    def __repr__(self) -> str:
        return f"Producto(codigo={self.__codigo!r}, nombre={self.__nombre!r}, stock={self.__stock_actual})"