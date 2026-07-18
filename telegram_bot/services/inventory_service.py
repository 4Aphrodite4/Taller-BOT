import requests

FASTAPI_URL = "http://127.0.0.1:8000"


def buscar_producto(texto: str):
    """
    Consulta la API del inventario.
    """

    try:
        response = requests.get(f"{FASTAPI_URL}/buscar/{texto}")

        if response.status_code == 200:
            return response.json()

        return {"mensaje": "No encontrado"}

    except Exception as e:
        return {"error": str(e)}