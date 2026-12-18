"""Inicializa la base de datos e importa los routers."""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from core.excepciones import NotFoundError
from core.database import inicializar_base_de_datos
from routers import libro_router

inicializar_base_de_datos()

app = FastAPI()

@app.get("/")
def leer_raiz():
    """Retorna un mensaje de bienvenida para
    verificar que el backend este funcionando.
    """

    return {"mensaje": "Backend de Mini Librería funcionando con exito."}

@app.exception_handler(NotFoundError)
async def manejar_no_encontrado(request: Request, exc: NotFoundError):
    """Convierte NotFoundError en una respuesta HTTP 404."""
    return JSONResponse(
        status_code=404,
        content={"detail": str(exc)}
    )

app.include_router(libro_router.router)
0