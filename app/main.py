import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("API_URL", "https://jsonplaceholder.typicode.com/posts/1")


def obtener_datos():
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        print("La petición tardó demasiado.")
        return None
    except requests.exceptions.RequestException as exc:
        print(f"Error al consumir la API: {exc}")
        return None


def main():
    datos = obtener_datos()
    if datos:
        print("Título:", datos.get("title"))
        print("Cuerpo:", datos.get("body"))
    else:
        print("No se pudieron obtener datos.")


if __name__ == "__main__":
    main()
