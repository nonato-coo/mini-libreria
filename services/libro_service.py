"""Define la clase 'LibroService'

Metodos: 
    _to_dict(self, libro: Libro) -> dict | _obtener_id(self, id_libro: int) -> Libr
    registrar(self, data) -> dict | listar_uno(self, id_libro: int) -> dict
    listar_todos(self) -> list[dict] | eliminar(self, id_libro: int) -> None
"""

from domain.libro import Libro
from repositories.libro_repo import LibroRepository
from core.excepciones import NotFoundError

class LibroService:
    """Gestiona las operaciones y reglas de los libros."""

    def __init__(self):
        """Inicializa el servicio y el repositorio de libros."""
        self.libro_repository = LibroRepository()

    def _obtener_id(self, id_libro: int) -> Libro:
        """Busca un libro por su ID. Lanza NotFoundError si no existe."""
        libro = self.libro_repository.listar_uno(id_libro)
        if not libro:
            raise NotFoundError("Libro no encontrado")
        return libro

    def registrar(self, data) -> dict:
        """Registra un nuevo libro y devuelve sus datos."""
        libro = Libro(data.titulo, data.autor, data.disponible)
        libro.id = self.libro_repository.registrar(libro)
        return Libro.to_dict(libro)

    def listar_uno(self, id_libro: int) -> dict:
        """Obtiene los datos de un libro específico."""
        return Libro.to_dict(self._obtener_id(id_libro))

    def listar_todos(self) -> list[dict]:
        """Devuelve una lista con todos los libros registrados."""
        return [Libro.to_dict(libro) for libro in self.libro_repository.listar_todos()]

    def eliminar(self, id_libro: int) -> str:
        """Elimina un libro existente."""
        self._obtener_id(id_libro)
        self.libro_repository.eliminar(id_libro)
        return "Libro eliminado con exito."
