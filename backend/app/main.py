from fastapi import FastAPI

app = FastAPI()

# Simulación de inventario (por ahora)
productos = [
    {"nombre": "Aceite 20W50", "stock": 15},
    {"nombre": "Filtro de aceite", "stock": 8},
    {"nombre": "Llave 17mm", "stock": 3}
]

@app.get("/")
def home():
    return {"message": "TallerBot API funcionando 🚀"}

@app.get("/buscar/{nombre}")
def buscar_producto(nombre: str):
    for p in productos:
        if nombre.lower() in p["nombre"].lower():
            return p
    return {"mensaje": "Producto no encontrado"}