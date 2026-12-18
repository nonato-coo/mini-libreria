"""Define los esquemas Pydantic de los libros"""

from pydantic import BaseModel

class LibroCreate(BaseModel):
    """"Esquema de creación"""
    titulo: str
    autor: str
    disponible: int = 1
