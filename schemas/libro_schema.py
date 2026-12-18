"""Define los esquemas Pydantic de los libros."""

from pydantic import BaseModel, Field

class LibroCreate(BaseModel):
    """"Esquema de creación."""
    titulo: str
    autor: str
    disponible: int = Field(default=1, ge=0, le=1)
