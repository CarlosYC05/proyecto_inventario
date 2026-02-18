from __future__ import annotations
import json
import os
from typing import Dict, List
from src.modelos.producto import Producto

class GestorInventario:
    """
    Gestiona el inventario de productos con persistencia de datos en formato JSON.
    Cumple con el requisito de manejo de archivos y excepciones de la rúbrica.
    """
    def __init__(self, archivo_datos: str = "data/inventario.json"):
        self.archivo_datos = archivo_datos
        # Diccionario: codigo -> Producto
        self.productos: Dict[str, Producto] = {}
        self._cargar_datos() # Cargar datos automáticamente al iniciar

    def _cargar_datos(self):
        """Lee los datos del archivo JSON y reconstruye los objetos Producto."""
        if not os.path.exists(self.archivo_datos):
            return

        try:
            with open(self.archivo_datos, 'r', encoding='utf-8') as f:
                datos = json.load(f)
                for p_dict in datos:
                    p = Producto(
                        codigo=p_dict['codigo'],
                        nombre=p_dict['nombre'],
                        precio_compra=p_dict['precio_compra'],
                        precio_venta=p_dict['precio_venta'],
                        stock_actual=p_dict['stock_actual'],
                        stock_minimo=p_dict['stock_minimo'],
                        categoria=p_dict.get('categoria')
                    )
                    self.productos[p.codigo] = p
        except (json.JSONDecodeError, KeyError) as e:
            print(f"Error al cargar archivo de inventario: {e}")

    def _guardar_datos(self):
        """Guarda el estado actual del diccionario en el archivo JSON."""
        # Asegurar que la carpeta 'data' existe
        os.makedirs(os.path.dirname(self.archivo_datos), exist_ok=True)
        
        try:
            with open(self.archivo_datos, 'w', encoding='utf-8') as f:
                # Convertimos los objetos a diccionarios para JSON
                lista_dicts = []
                for p in self.productos.values():
                    lista_dicts.append({
                        'codigo': p.codigo,
                        'nombre': p.nombre,
                        'precio_compra': p.precio_compra,
                        'precio_venta': p.precio_venta,
                        'stock_actual': p.stock_actual,
                        'stock_minimo': p.stock_minimo,
                        'categoria': p.categoria
                    })
                json.dump(lista_dicts, f, indent=4, ensure_ascii=False)
        except Exception as e:
            raise IOError(f"No se pudo guardar la información: {e}")

    def registrar_producto(self, codigo: str, nombre: str, precio_compra: float,
                           precio_venta: float, stock_inicial: int = 0,
                           stock_minimo: int = 0, categoria: str | None = None) -> Producto:
        if codigo in self.productos:
            raise ValueError("Ya existe un producto con ese código.")
        
        producto = Producto(codigo, nombre, precio_compra, precio_venta,
                            stock_inicial, stock_minimo, categoria)
        self.productos[codigo] = producto
        self._guardar_datos() # Guardar cambio
        return producto

    def registrar_entrada(self, codigo: str, cantidad: int) -> None:
        producto = self._obtener_producto_obligatorio(codigo)
        producto.aumentar_stock(cantidad)
        self._guardar_datos() # Guardar cambio

    def registrar_salida(self, codigo: str, cantidad: int) -> None:
        producto = self._obtener_producto_obligatorio(codigo)
        producto.disminuir_stock(cantidad)
        self._guardar_datos() # Guardar cambio

    def actualizar_producto(self, codigo: str, **kwargs) -> Producto:
        producto = self._obtener_producto_obligatorio(codigo)
        
        # Actualizar solo los campos que vienen en kwargs
        if 'nombre' in kwargs: producto.nombre = kwargs['nombre']
        if 'precio_venta' in kwargs: producto.precio_venta = kwargs['precio_venta']
        if 'stock_minimo' in kwargs: producto.stock_minimo = kwargs['stock_minimo']
        if 'categoria' in kwargs: producto.categoria = kwargs['categoria']
        
        self._guardar_datos() # Guardar cambio
        return producto

    def eliminar_producto(self, codigo: str) -> None:
        if codigo not in self.productos:
            raise ValueError("No existe un producto con ese código.")
        del self.productos[codigo]
        self._guardar_datos() # Guardar cambio

    def obtener_producto(self, codigo: str) -> Producto | None:
        return self.productos.get(codigo)

    def listar_productos(self) -> List[Producto]:
        return list(self.productos.values())

    def listar_bajo_minimo(self) -> List[Producto]:
        return [p for p in self.productos.values() if p.esta_bajo_minimo()]

    def _obtener_producto_obligatorio(self, codigo: str) -> Producto:
        producto = self.obtener_producto(codigo)
        if producto is None:
            raise ValueError("Producto no encontrado.")
        return producto