from src.servicios.gestor_inventario import GestorInventario
from src.servicios.autenticacion import GestorUsuarios
from src.modelos.cliente import Cliente
from src.servicios.gestor_ventas import GestorVentas


def menu_admin(gestor_inventario: GestorInventario):
    while True:
        print("\n=== MENÚ ADMINISTRADOR ===")
        print("1. Registrar producto")
        print("2. Listar productos")
        print("3. Editar producto")
        print("4. Eliminar producto")
        print("5. Registrar entrada de stock")
        print("6. Registrar salida de stock")
        print("7. Listar productos bajo stock mínimo")
        print("0. Salir")
        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":

                while True:
                    codigo = input("Código: ").strip()
                    if not codigo:
                        print("❌ El código no puede estar vacío.")
                        continue

                    if gestor_inventario.obtener_producto(codigo) is not None:
                        print("❌ Ya existe un producto con ese código. Intenta con otro.")
                        continue

                    break

                nombre = input("Nombre: ")
                precio_compra = float(input("Precio de compra: "))
                precio_venta = float(input("Precio de venta: "))
                stock_inicial = int(input("Stock inicial: "))
                stock_minimo = int(input("Stock mínimo (0 si no aplica): "))
                categoria = input("Categoría (opcional, ENTER para omitir): ").strip() or None

                producto = gestor_inventario.registrar_producto(
                    codigo, nombre, precio_compra, precio_venta,
                    stock_inicial, stock_minimo, categoria
                )
                print("✅ Producto registrado:", producto)

            elif opcion == "2":
                productos = gestor_inventario.listar_productos()
                if not productos:
                    print("No hay productos registrados.")
                else:
                    print("\n--- LISTA DE PRODUCTOS ---")
                    for p in productos:
                        print(f"- {p.codigo} | {p.nombre} | Stock: {p.stock_actual} | Mín: {p.stock_minimo}")

            elif opcion == "3":
                codigo = input("Código del producto a editar: ")
                producto = gestor_inventario.obtener_producto(codigo)
                if not producto:
                    print("❌ Producto no encontrado.")
                    continue

                print("Deja en blanco lo que NO quieras modificar.")
                nuevo_nombre = input(f"Nuevo nombre ({producto.nombre}): ").strip() or None
                nuevo_precio_compra = input(f"Nuevo precio compra ({producto.precio_compra}): ").strip() or None
                nuevo_precio_venta = input(f"Nuevo precio venta ({producto.precio_venta}): ").strip() or None
                nuevo_stock_minimo = input(f"Nuevo stock mínimo ({producto.stock_minimo}): ").strip() or None
                nueva_categoria = input(f"Nueva categoría ({producto.categoria}): ").strip() or None

                gestor_inventario.actualizar_producto(
                    codigo,
                    nombre=nuevo_nombre,
                    precio_compra=float(nuevo_precio_compra) if nuevo_precio_compra else None,
                    precio_venta=float(nuevo_precio_venta) if nuevo_precio_venta else None,
                    stock_minimo=int(nuevo_stock_minimo) if nuevo_stock_minimo else None,
                    categoria=nueva_categoria
                )
                print("✅ Producto actualizado correctamente.")

            elif opcion == "4":
                codigo = input("Código del producto a eliminar: ")
                gestor_inventario.eliminar_producto(codigo)
                print("🗑️ Producto eliminado correctamente.")

            elif opcion == "5":
                codigo = input("Código del producto: ")
                cantidad = int(input("Cantidad de entrada: "))
                gestor_inventario.registrar_entrada(codigo, cantidad)
                print("✅ Entrada registrada correctamente.")

            elif opcion == "6":
                codigo = input("Código del producto: ")
                cantidad = int(input("Cantidad de salida: "))
                gestor_inventario.registrar_salida(codigo, cantidad)
                print("✅ Salida registrada correctamente.")

            elif opcion == "7":
                productos_bajos = gestor_inventario.listar_bajo_minimo()
                if not productos_bajos:
                    print("✅ No hay productos bajo el stock mínimo.")
                else:
                    print("\n--- PRODUCTOS BAJO STOCK MÍNIMO ---")
                    for p in productos_bajos:
                        print(f"- {p.codigo} | {p.nombre} | Stock: {p.stock_actual} | Mín: {p.stock_minimo}")

            elif opcion == "0":
                print("Saliendo del menú de administrador...")
                break
            else:
                print("Opción inválida.")
        except ValueError as e:
            print("❌ Error:", e)


def menu_vendedor(gestor_inventario: GestorInventario, gestor_ventas: GestorVentas, usuario):
    while True:
        print("\n=== MENÚ VENDEDOR ===")
        print("1. Registrar nueva venta")
        print("2. Listar productos")
        print("0. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre_cliente = input("Nombre del cliente: ")
            documento_cliente = input("Documento del cliente: ")
            cliente = Cliente(nombre_cliente, documento_cliente)

            venta = gestor_ventas.crear_venta(cliente, usuario)
            print(f"🧾 Venta creada (ID: {venta.id_venta}). Agregue productos:")

            while True:
                codigo = input("Código del producto (o 'F' para finalizar): ").strip()
                if codigo.upper() == "F":
                    break
                cantidad = int(input("Cantidad: "))
                try:
                    gestor_ventas.agregar_item_a_venta(venta, codigo, cantidad)
                    print("✅ Producto agregado a la venta.")
                except ValueError as e:
                    print("❌ Error al agregar producto:", e)

            if not venta.detalles:
                print("No se agregaron productos. Venta cancelada.")
            else:
                total = gestor_ventas.confirmar_venta(venta)
                print(f"✅ Venta confirmada. Total: {total:.2f}")

        elif opcion == "2":
            productos = gestor_inventario.listar_productos()
            if not productos:
                print("No hay productos registrados.")
            else:
                print("\n--- LISTA DE PRODUCTOS ---")
                for p in productos:
                    print(f"- {p.codigo} | {p.nombre} | Stock: {p.stock_actual} | Precio venta: {p.precio_venta}")
        elif opcion == "0":
            print("Saliendo del menú de vendedor...")
            break
        else:
            print("Opción inválida.")

def menu_cliente(gestor_inventario: GestorInventario, gestor_ventas: GestorVentas, usuario):
    while True:
        print("\n=== MENÚ CLIENTE ===")
        print("1. Ver productos disponibles")
        print("2. Realizar compra")
        print("0. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            productos = gestor_inventario.listar_productos()
            if not productos:
                print("No hay productos disponibles.")
            else:
                print("\n--- PRODUCTOS DISPONIBLES ---")
                for p in productos:
                    print(f"- {p.codigo} | {p.nombre} | Stock: {p.stock_actual} | Precio: {p.precio_venta}")
        elif opcion == "2":
            # El cliente se usa a sí mismo como 'Cliente' de la venta
            nombre_cliente = usuario.nombre_usuario
            documento_cliente = "SIN-DOC"  # opcional, puedes pedirlo si quieres
            cliente = Cliente(nombre_cliente, documento_cliente)

            venta = gestor_ventas.crear_venta(cliente, usuario)
            print(f"🛒 Compra creada (ID: {venta.id_venta}). Agregue productos:")

            while True:
                codigo = input("Código del producto (o 'F' para finalizar): ").strip()
                if codigo.upper() == "F":
                    break
                cantidad = int(input("Cantidad: "))
                try:
                    gestor_ventas.agregar_item_a_venta(venta, codigo, cantidad)
                    print("✅ Producto agregado a la compra.")
                except ValueError as e:
                    print("❌ Error al agregar producto:", e)

            if not venta.detalles:
                print("No se agregaron productos. Compra cancelada.")
            else:
                total = gestor_ventas.confirmar_venta(venta)
                print(f"✅ Compra confirmada. Total: {total:.2f}")
        elif opcion == "0":
            print("Saliendo del menú de cliente...")
            break
        else:
            print("Opción inválida.")



def main():
    gestor_inventario = GestorInventario()
    gestor_usuarios = GestorUsuarios()
    gestor_ventas = GestorVentas(gestor_inventario)

    # Usuarios por defecto
    gestor_usuarios.crear_usuario("admin", "admin123", "ADMIN")
    gestor_usuarios.crear_usuario("vendedor1", "vend123", "VENDEDOR")
    gestor_usuarios.crear_usuario("cliente1", "cli123", "CLIENTE")

    print("=== SISTEMA DE INVENTARIO (SIN INTERFAZ GRÁFICA) ===")

    while True:
        print("\n--- INICIO DE SESIÓN ---")
        username = input("Usuario (o 'SALIR' para terminar): ").strip()
        if username.upper() == "SALIR":
            print("Saliendo del sistema... 👋")
            break

        password = input("Contraseña: ")

        usuario = gestor_usuarios.autenticar(username, password)
        if not usuario:
            print("❌ Credenciales incorrectas. Intente de nuevo.")
            continue

        print(f"✅ Bienvenido, {usuario.nombre_usuario} (rol: {usuario.rol})")

        if usuario.es_admin():
            menu_admin(gestor_inventario)
        elif usuario.rol == "VENDEDOR":
            menu_vendedor(gestor_inventario, gestor_ventas, usuario)
        elif usuario.rol == "CLIENTE":
            menu_cliente(gestor_inventario, gestor_ventas, usuario)
        else:
            print("Rol no soportado por el sistema.")


        print("\nHas cerrado sesión.")
        print("¿Deseas iniciar sesión con otro usuario?")
        resp = input("Escribe 'S' para cambiar de usuario o cualquier otra tecla para salir: ").strip().upper()
        if resp != "S":
            print("Saliendo del sistema... 👋")
            break



if __name__ == "__main__":
    main()
