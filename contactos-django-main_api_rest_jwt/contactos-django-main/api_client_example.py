"""
Cliente de ejemplo en Python que consume la API REST con JWT.

Uso:
    1. Levanta el servidor:
        python manage.py runserver

    2. Ejecuta este cliente (en otra terminal, mismo entorno):
        python api_client_example.py
"""

import requests

BASE = "http://127.0.0.1:8000"

USERNAME = "Melina"      # cambia por tu usuario
PASSWORD = "Antonio2530."   # cambia por tu contraseña


def get_token():
    r = requests.post(
        f"{BASE}/api/auth/token/",
        data={"username": USERNAME, "password": PASSWORD},
        timeout=10,
    )
    r.raise_for_status()
    data = r.json()
    return data["access"]


def main():
    token = get_token()
    headers = {"Authorization": f"Bearer {token}"}

    # listar contactos
    r = requests.get(f"{BASE}/api/contacts/", headers=headers, timeout=10)
    print("Lista de contactos:", r.status_code, r.json())

    # crear contacto de ejemplo (asumiendo que ya existe al menos un Tag con id=1)
    nuevo = {
        "name": "Juan Perez",
        "email": "juan@example.com",
        "phone": "+56912345678",
        "tag_ids": [1],
    }
    r = requests.post(
        f"{BASE}/api/contacts/", json=nuevo, headers=headers, timeout=10
    )
    print("Crear contacto:", r.status_code, r.json())


if __name__ == "__main__":
    main()
