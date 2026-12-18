"""Inicializa la base de datos, importa los routers y """

from fastapi import FastAPI
from core.database import inicializar_base_de_datos
from routers import libro_router

inicializar_base_de_datos()

app = FastAPI()

@app.get("/")
def leer_raiz():
    """Retorna un mensaje de bienvenida para
    verificar que el backend este funcionando
    """

    return {"mensaje": "Backendd de Mini Librería funcionando con exito."}

app.include_router(libro_router.router)
