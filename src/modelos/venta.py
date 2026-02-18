from __future__ import annotations
from datetime import datetime
from typing import List
from .detalle_venta import DetalleVenta
from .cliente import Cliente
from .usuario import Usuario


class Venta:
    contador_id = 1

    def __init__(self, cliente: Cliente, usuario: Usuario, fecha: datetime | None = None):
        self.id_venta = Venta.contador_id
        Venta.contador_id += 1
        self.cliente = cliente
        self.usuario = usuario
        self.fecha = fecha or datetime.now()
        self.detalles: List[DetalleVenta] = []
        self.total: float = 0.0

    def agregar_detalle(self, detalle: DetalleVenta) -> None:
        self.detalles.append(detalle)
        self.calcular_total()

    def calcular_total(self) -> float:
        self.total = sum(d.subtotal for d in self.detalles)
        return self.total

    def __repr__(self) -> str:
        return f"Venta(id={self.id_venta}, total={self.total:.2f}, items={len(self.detalles)})"
