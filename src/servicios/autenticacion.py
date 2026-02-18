from __future__ import annotations
from typing import Dict
from src.modelos.usuario import Usuario, Administrador, Vendedor


class GestorUsuarios:
    def __init__(self):
        # username -> Usuario
        self.usuarios: Dict[str, Usuario] = {}

    def crear_usuario(self, nombre_usuario: str, password: str, rol: str) -> Usuario:
        if nombre_usuario in self.usuarios:
            raise ValueError("Ya existe un usuario con ese nombre.")
        rol = rol.upper()
        if rol == "ADMIN":
            usuario = Administrador(nombre_usuario, password)
        elif rol == "VENDEDOR":
            usuario = Vendedor(nombre_usuario, password)
        elif rol == "CLIENTE":
            usuario = Usuario(nombre_usuario, password, rol="CLIENTE")
        else:
            raise ValueError("Rol no válido. Use 'ADMIN', 'VENDEDOR' o 'CLIENTE'.")

        # 🔹 AQUÍ LO GUARDAMOS
        self.usuarios[nombre_usuario] = usuario
        return usuario

    def autenticar(self, nombre_usuario: str, password: str) -> Usuario | None:
        usuario = self.usuarios.get(nombre_usuario)
        if usuario and usuario.password == password:
            return usuario
        return None
