"""Define la clase 'Libro', hereda de 'Entidad'.

Atributos: id(int) | titulo(str) | autor(str) | disponible(int) = 1
Metodos: to_dict() -> dict
"""

from domain.entidad import Entidad
from core.config import DISPONIBILIDADES

class Libro(Entidad):
    """Clase que representa un libro del sistema."""

    def __init__(self, titulo: str, autor: str,
                 disponible: int = 1, id_libro: int = None) -> None:
        """Constructor que inicializa el libro, llamando al constructor de Entidad"""
        super().__init__(id_libro)
        self.titulo = titulo
        self.autor = autor
        self._disponible = disponible

    @property
    def disponible(self) -> int:
        """Propiedad que retorna la disponibilidad del libro."""
        return self._disponible

    @disponible.setter
    def _disponible(self, nueva_disponibilidad: int) -> None:
        """Setter que cambia la disponibilidad del libro"""
        self._disponible = nueva_disponibilidad

    def cambiar_disponible(self, nueva_disponibilidad: int) -> int:
        """Verifica si el nuevo estado es valido, y lo cambia"""
        if nueva_disponibilidad in DISPONIBILIDADES:
            self._disponible(nueva_disponibilidad)
        else:
            raise ValueError(f"Estado no valido: {nueva_disponibilidad}.")

    def to_dict(self) -> dict:
        return {
            "id": self._id,
            "titulo": self.titulo,
            "autor": self.autor,
            "disponible": self._disponible
        }
