"""Define la clase 'LibroService'

Metodos:
"""

from domain.libro import Libro
from repositories.libro_repo import LibroRepository
from core.excepciones import NotFoundError

class LibroService:
    """Gestiona"""

    def __init__(self):
        self.libro_repository = LibroRepository()

    def _to_dict(self, libro: Libro) -> dict:
        """..."""
        datos = libro.to_dict()
        return datos

    def _obtener_id(self, id_libro: int) -> Libro:
        """..."""
        libro = self.libro_repository.listar_uno(id_libro)

        if not libro:
            raise NotFoundError("Libro no encontrado")

        return libro

    def registrar(self, data) -> dict:
        """..."""
        libro = Libro(data.titulo, data.autor, data.disponible)
        libro.id = self.libro_repository.registrar(libro)
        return self._to_dict(libro)

    def listar_uno(self, id_libro: int) -> dict:
        """..."""
        return self._to_dict(self._obtener_id(id_libro))

    def listar_todos(self) -> list[dict]:
        """..."""
        return [self._to_dict(l) for l in self.libro_repository.listar_todos()]

    def eliminar(self, id_libro: int) -> None:
        """..."""
        self.libro_repository.eliminar(id_libro)
        return None
