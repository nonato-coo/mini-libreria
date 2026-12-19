"""Define los endpoints CRUD de los prestamos"""

from fastapi import APIRouter
from schemas.prestamo_schema import PrestamoCreate
from services.prestamo_service import PrestamoService

router = APIRouter(tags=["Prestamos"])
service = PrestamoService()

@router.post("/prestamos")
def prestar(data: PrestamoCreate) -> dict:
    """Crear UN prestamo"""
    return service.prestar(data)

@router.get("/prestamos/{id_prestamo}")
def listar_uno(id_libro: int) -> dict:
    """Listar UN prestamo"""
    return service.listar_uno(id_libro)

@router.get("/prestamos")
def listar_todos() -> list[dict]:
    """Listar TODOS los prestamos"""
    return service.listar_todos()

@router.delete("/prestamos/{id_prestamo}")
def devolver(id_libro: int) -> None:
    """Devolver UN prestamo"""
    return service.devolver(id_libro)
