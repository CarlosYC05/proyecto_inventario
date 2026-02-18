from __future__ import annotations
import json
import os
from typing import List
from src.modelos.venta import Venta
from src.modelos.detalle_venta import DetalleVenta
from src.modelos.cliente import Cliente
from src.modelos.usuario import Usuario, Administrador, Vendedor
from src.servicios.gestor_inventario import GestorInventario

class GestorVentas:
    """
    Gestiona el ciclo de vida de las ventas y su almacenamiento persistente.
    Coordina con GestorInventario para la actualización de existencias.
    """
    def __init__(self, gestor_inventario: GestorInventario, archivo_datos: str = "data/ventas.json"):
        self.gestor_inventario = gestor_inventario
        self.archivo_datos = archivo_datos
        self.ventas: List[Venta] = []
        self._cargar_datos()

    def _cargar_datos(self):
        """Carga el historial de ventas desde un archivo JSON."""
        if not os.path.exists(self.archivo_datos):
            return
        
        try:
            with open(self.archivo_datos, 'r', encoding='utf-8') as f:
                datos = json.load(f)
                pass 
        except Exception as e:
            print(f"Error al cargar ventas: {e}")

    def _guardar_datos(self):
        """Persiste todas las ventas confirmadas en disco."""
        os.makedirs(os.path.dirname(self.archivo_datos), exist_ok=True)
        try:
            with open(self.archivo_datos, 'w', encoding='utf-8') as f:
                # Serializamos los datos relevantes de la venta
                ventas_dict = []
                for v in self.ventas:
                    ventas_dict.append({
                        "id": v.id_venta,
                        "cliente": v.cliente.nombre, 
                        "usuario": v.usuario.nombre_usuario,
                        "total": v.total,
                        "fecha": str(v.fecha) if hasattr(v, 'fecha') else "N/A"
                    })
                json.dump(ventas_dict, f, indent=4)
        except Exception as e:
            print(f"Error al guardar ventas: {e}")

    def crear_venta(self, cliente: Cliente, usuario: Usuario) -> Venta:
        """Inicia una nueva transacción de venta."""
        venta = Venta(cliente, usuario)
        # No la guardamos en la lista general hasta que se confirme, 
        # o la guardamos pero marcamos como pendiente.
        return venta

    def agregar_item_a_venta(self, venta: Venta, codigo_producto: str, cantidad: int) -> DetalleVenta:
        """Valida stock y añade un producto al carrito de la venta actual."""
        producto = self.gestor_inventario.obtener_producto(codigo_producto)
        
        if producto is None:
            raise ValueError(f"El producto con código '{codigo_producto}' no existe.")
            
        if cantidad > producto.stock_actual:
            raise ValueError(f"Stock insuficiente para '{producto.nombre}'. Disponible: {producto.stock_actual}")
        
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a cero.")

        detalle = DetalleVenta(producto, cantidad)
        venta.agregar_detalle(detalle)
        return detalle

    def confirmar_venta(self, venta: Venta) -> float:
        """Finaliza la venta, descuenta stock y guarda en el historial persistente."""
        if not venta.detalles:
            raise ValueError("No se puede confirmar una venta sin productos.")

        # Descuenta stock de todos los productos involucrados
        for detalle in venta.detalles:
            self.gestor_inventario.registrar_salida(detalle.producto.codigo, detalle.cantidad)
        
        self.ventas.append(venta)
        self._guardar_datos() # Persistencia inmediata
        return venta.total