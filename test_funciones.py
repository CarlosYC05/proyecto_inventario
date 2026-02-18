import unittest

from src.servicios.gestor_inventario import GestorInventario
from src.servicios.autenticacion import GestorUsuarios
from src.servicios.gestor_ventas import GestorVentas
from src.modelos.cliente import Cliente


class TestInventario(unittest.TestCase):
    def test_registrar_producto_y_stock(self):
        gi = GestorInventario()
        prod = gi.registrar_producto("P001", "Lapicero", 1.0, 1.5, stock_inicial=10)
        self.assertEqual(prod.stock_actual, 10)
        gi.registrar_entrada("P001", 5)
        self.assertEqual(prod.stock_actual, 15)
        gi.registrar_salida("P001", 3)
        self.assertEqual(prod.stock_actual, 12)

    def test_registrar_producto_repetido(self):
        gi = GestorInventario()
        gi.registrar_producto("P001", "Lapicero", 1.0, 1.5)
        with self.assertRaises(ValueError):
            gi.registrar_producto("P001", "Otro", 2.0, 3.0)


class TestUsuarios(unittest.TestCase):
    def test_crear_y_autenticar_admin(self):
        gu = GestorUsuarios()
        admin = gu.crear_usuario("admin", "1234", "ADMIN")
        self.assertTrue(admin.es_admin())
        usuario = gu.autenticar("admin", "1234")
        self.assertIsNotNone(usuario)
        self.assertEqual(usuario.nombre_usuario, "admin")


class TestVentas(unittest.TestCase):
    def test_venta_descuenta_stock(self):
        gi = GestorInventario()
        gi.registrar_producto("P001", "Lapicero", 1.0, 1.5, stock_inicial=10)
        gv = GestorVentas(gi)
        cliente = Cliente("Juan", "12345678")
        usuario_dummy = type("Dummy", (), {"nombre_usuario": "vendedor", "rol": "VENDEDOR"})()
        venta = gv.crear_venta(cliente, usuario_dummy)  # Para la prueba no importa el tipo exacto
        gv.agregar_item_a_venta(venta, "P001", 2)
        total = gv.confirmar_venta(venta)

        self.assertEqual(total, 2 * 1.5)
        prod = gi.obtener_producto("P001")
        self.assertEqual(prod.stock_actual, 8)


if __name__ == "__main__":
    unittest.main()
