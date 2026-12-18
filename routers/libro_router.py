"""Define los endpoints CRUD de los libros"""

from typing import Optional
from fastapi import APIRouter
from schemas.libro_schema import LibroCreate
from services.libro_service import LibroService

router = APIRouter(tags=["Libros"])
service = LibroService()

@router.post("/libros")
def registrar(data: LibroCreate) -> dict:
    """Crear UN libro"""
    return service.registrar(data)

@router.get("/libros/{id_libro}")
def listar_uno(id_libro: Optional[int]) -> dict:
    """Listar UN libro"""
    return service.listar_uno(id_libro)

@router.get("/libros")
def listar_todos() -> list[dict]:
    """Listar TODOS los libros"""
    return service.listar_todos()

@router.delete("/libros/{id_libro}")
def eliminar(id_libro: int) -> dict:
    """Elimnar UN libro"""
    return service.eliminar(id_libro)
