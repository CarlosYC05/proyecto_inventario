# Sistema de Inventario con Interfaz Gráfica

Este proyecto es un sistema de inventario que ahora incluye interfaces gráficas usando PyQt5.

## Requisitos

- Python 3.8+
- PyQt5

## Instalación

1. Clona o descarga el proyecto.
2. Crea un entorno virtual: `python -m venv .venv`
3. Activa el entorno: `.venv\Scripts\activate` (Windows)
4. Instala dependencias: `pip install PyQt5`

## Ejecución

Para ejecutar la versión con interfaz gráfica:

```bash
python gui_main.py
```

Para la versión de consola (original):

```bash
python main.py
```

## Usuarios por Defecto

- Admin: usuario `admin`, contraseña `admin123`
- Vendedor: usuario `vendedor1`, contraseña `vend123`
- Cliente: usuario `cliente1`, contraseña `cli123`

## Estructura

- `src/modelos/`: Clases de datos (Producto, Venta, etc.)
- `src/servicios/`: Lógica de negocio (GestorInventario, GestorVentas, etc.)
- `src/gui/`: Interfaces gráficas (Login, AdminMenu, etc.)
- `main.py`: Versión consola
- `gui_main.py`: Versión gráfica