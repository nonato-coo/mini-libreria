"""Define la clase 'PrestamoRepository'

Metodos:
    _mapear(self, row) -> Prestamo,
    prestar(self, prestamo: Prestamo) -> int
    listar_todos(self) -> list[Prestamo]
    devolver(self, id_prestamo: int) -> None
"""

from core.database import obtener_conexion
from domain.prestamo import Prestamo

class PrestamoRepository:
    """Gestiona la conexión con la tabla 'prestamos' de la base de datos"""

    def _mapear(self, row) -> Prestamo:
        """Convierte la fila de la base de datos en un objeto Prestamo"""
        return Prestamo(
            id_prestamo = row["id"],
            id_libro = row["id_libro"],
            nombre_persona = row["nombre_persona"],
            fecha_prestamo = row["fecha_prestamo"]
        )

    def prestar(self, prestamo: Prestamo) -> int:
        """Crea (presta un libro) un prestamo nuevo en la base de datos."""
        conexion = obtener_conexion()
        cursor = conexion.cursor()

        cursor.execute(
            """
            INSERT INTO prestamos(id_libro, nombre_persona, fecha_prestamo)
            VALUES (?, ?, ?)
            """,
            (prestamo.id_libro, prestamo.nombre_persona, prestamo.fecha_prestamo,)
        )

        conexion.commit()
        nuevo_id = cursor.lastrowid
        conexion.close()
        return nuevo_id

    def listar_uno(self, id_prestamo: int) -> list[Prestamo]:
        """Lista un prestamo de la base de datos."""
        conexion = obtener_conexion()

        fila = conexion.execute(
            """
            SELECT * FROM prestamos WHERE id_prestamo = ?
            """,
            (id_prestamo,)
        ).fetchone()

        conexion.close()
        return self._mapear(fila) if fila else None

    def listar_todos(self) -> list[Prestamo]:
        """Lista todos los prestamos de la base de datos."""
        conexion = obtener_conexion()

        filas = conexion.execute(
            """
            SELECT * FROM prestamos
            """
        ).fetchall()

        conexion.close()
        return [self._mapear(f) for f in filas]

    def devolver(self, id_prestamo: int) -> None:
        """Elimina (devuelve un libro) un prestamo especifico de la base de datos."""
        conexion = obtener_conexion()

        conexion.execute("""
            DELETE FROM prestamos WHERE id = ?""",
            (id_prestamo,)
        )

        conexion.commit()
        conexion.close()
