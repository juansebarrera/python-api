import os
import requests
from dotenv import load_dotenv

from app.storage import list_posts, save_post

load_dotenv()

API_URL = os.getenv("API_URL", "https://jsonplaceholder.typicode.com/posts/1")


def obtener_datos():
    """Fetch a single post from the configured API."""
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


def mostrar_posts_guardados():
    """Print the posts currently stored in SQLite."""
    posts = list_posts()
    if not posts:
        print("No hay posts guardados.")
        return

    print("Posts guardados:")
    for post in posts:
        print(f"- {post['id']}: {post['title']}")


def main():
    """Load the data from the API, persist it locally, and display stored posts."""
    datos = obtener_datos()
    if datos:
        save_post(datos)
        print("Título:", datos.get("title"))
        print("Cuerpo:", datos.get("body"))
        print("Datos guardados correctamente.")
    else:
        print("No se pudieron obtener datos.")

    mostrar_posts_guardados()


if __name__ == "__main__":
    main()
