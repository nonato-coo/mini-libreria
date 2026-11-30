"""Define la clase 'Entidad', hereda a
las clases 'Libro' y 'Prestamo'.

Atributos: 
    id(int)
Metodos: 
    id() -> int | None
    id(id_entidad: int) -> None
    to_dict() -> dict
"""

class Entidad:
    """Clase madre de la que heredan las demas clases del sistema"""

    def __init__(self, id_entidad: int | None) -> None:
        """Constructor que inicializa a la entidad con un identificador opcional."""
        self._id = id_entidad

    @property
    def id(self) -> int | None:
        """Propiedad que retorna el ID de la entidad."""
        return self._id

    @id.setter
    def id(self, nuevo_id_entidad: int | None) -> None:
        """Setter que actualiza el ID de la entidad."""
        self._id = nuevo_id_entidad

    def to_dict(self) -> dict:
        """Convierte la entidad en un diccionario."""
        raise NotImplementedError("Cada clase hija debe de implementar to_dict()")
