"""Define la clase 'Prestamo', hereda de 'Entidad'.

Atributos: id(int) | nombre_persona(str) | fecha_prestamo(str)
Metodos: to_dict() -> dict
"""

from domain.entidad import Entidad

class Prestamo(Entidad):
    """Clase que representa un prestamo del sistema."""

    def __init__(self, id_libro: int, nombre_persona: str,
                 fecha_prestamo: str, id_prestamo: int = None) -> None:
        """Constructor que inicializa el prestamo, llamando al constructor de Entidad"""
        super().__init__(id_prestamo)
        self.id_libro = id_libro
        self.nombre_persona = nombre_persona
        self.fecha_prestamo = fecha_prestamo

    def to_dict(self):
        return {
            "id": self._id,
            "id_libro": self.id_libro,
            "nombre_persona": self.nombre_persona,
            "fecha_prestamo": self.fecha_prestamo
        }
