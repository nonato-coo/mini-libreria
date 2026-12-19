"""Define los esquemas Pydantic de los prestamos."""

from pydantic import BaseModel, Field

class PrestamoCreate(BaseModel):
    """Esquema de creación."""
    id_libro: int
    nombre_persona: str
    fecha_prestamo: str