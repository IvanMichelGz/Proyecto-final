import sys
import os
import json
os.system("cls")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from db.factory import get_dao_from_config
from db.models.user import User

def main():
    dao = get_dao_from_config("config.json")

    # Crear usuarios de prueba
    usuarios = [
        User(524, "Ana Torres", "ana.tobdshjjdres@45example.com", "2025-10-01"),
        User(742, "Luis Martínez", "luiss.hdcma45rtinez@example.com", "2025-10-05"),
        User(477881, "María López", "maris.lo54bhsxhjbpez@example.com", "2025-10-10")
    ]

    print("\nCREANDO USUARIOS")
    for user in usuarios:
        dao.add_user(user)
        print(f"Agregado: {user.nombre}")

    print("\nLISTA DE USUARIOS")
    todos = dao.get_all_user()
    for u in todos:
        print(f"{u.cliente_id} | {u.nombre} | {u.correo} | {u.fecha_registro}")

    print("\nACTUALIZANDO USUARIO")
    if todos:
        user_to_update = todos[0]
        user_to_update.nombre = "Ana T. Actualizada"
        dao.update_user(user_to_update.cliente_id, user_to_update)
        print(f"Usuario actualizado: {user_to_update.cliente_id}")

    print("\nCONSULTANDO USUARIO POR ID")
    user_id = todos[0].cliente_id
    usuario = dao.get_user_by_id(user_id)
    if usuario:
        print(f"Encontrado: {usuario.cliente_id} | {usuario.nombre}")

    print("\nELIMINANDO USUARIO")
    if len(todos) > 2:
        user_to_delete = todos[2]
        dao.delete_user(user_to_delete.cliente_id)
        print(f"Usuario eliminado: {user_to_delete.cliente_id}")

    print("\nLISTA FINAL DE USUARIOS")
    final = dao.get_all_user()
    for u in final:
        print(f"{u.cliente_id} | {u.nombre} | {u.correo} | {u.fecha_registro}")

if __name__ == "__main__":
    print("Importación exitosa")
    main()