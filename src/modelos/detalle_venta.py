from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .producto import Producto


class DetalleVenta:
    def __init__(self, producto: "Producto", cantidad: int, precio_unitario: float | None = None):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que cero.")
        self.producto = producto
        self.cantidad = int(cantidad)
        self.precio_unitario = float(precio_unitario) if precio_unitario is not None else float(producto.precio_venta)

    @property
    def subtotal(self) -> float:
        return self.cantidad * self.precio_unitario

    def __repr__(self) -> str:
        return f"DetalleVenta({self.producto.codigo!r}, cant={self.cantidad}, subtotal={self.subtotal})"
