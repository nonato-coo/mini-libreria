"""Define la clase 'PrestamoService'

Metodos: 
    _obtener_id(self, id_prestamo: int) -> Prestamo
    prestar(self, data) -> dict | listar_uno(self, id_prestamo: int) -> dict
    listar_todos(self) -> list[dict] | devolver(self, id_prestamo: int) -> str
"""

from repositories.prestamo_repo import PrestamoRepository
from domain.prestamo import Prestamo
from core.excepciones import NotFoundError

class PrestamoService():
    """Gestiona las operaciones y reglas de los prestamos."""
    def __init__(self):
        """Inicializa el servicio y el repositorio de prestamos."""
        self._repo = PrestamoRepository()

    def _obtener_id(self, id_prestamo: int) -> dict:
        """Busca un libro por su ID. Lanza NotFoundError si no existe."""
        prestamo = self._repo.listar_uno(id_prestamo)
        if not prestamo:
            raise NotFoundError("Prestamo no encontrado.")
        return prestamo

    def prestar(self, data) -> dict:
        """Registra un nuevo prestamo y devuelve sus datos."""
        prestamo = Prestamo(data.id_libro, data.nombre_persona, data.fecha_prestamo)
        prestamo.id = self._repo.prestar(prestamo)
        return Prestamo.to_dict(prestamo)

    def listar_uno(self, id_prestamo: int) -> dict:
        """Obtiene los datos de un prestamo específico."""        
        return Prestamo.to_dict(self._obtener_id(id_prestamo))

    def listar_todos(self) -> list[dict]:
        """Devuelve una lista con todos los prestamos registrados."""     
        return [Prestamo.to_dict(prestamo) for prestamo in self._repo.listar_todos()]

    def devolver(self, id_prestamo: int) -> str:
        """Devuelve un libro prestado"""
        self._obtener_id(id_prestamo)
        self._repo.devolver(id_prestamo)
        return "Libro devuelto con exito!"
