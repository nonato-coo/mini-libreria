"""Define la clase 'LibroRepository'

Metodos:
    _mapear(self, row) -> Libro
    registrar(self, libro: Libro) -> int
    listar_uno(self, id_libro: int) -> Libro | None
    listar_todos(self) -> list[Libro]
    eliminar(self, id_libro: int) -> None
"""

from core.database import obtener_conexion
from domain.libro import Libro

class LibroRepository():
    """Gestiona la conexión con la tabla 'libros' de la base de datos."""

    def _mapear(self, row) -> Libro:
        """Convierte la fila de la base de datos en un objeto Libro."""
        return Libro(
            id_libro = row["id"],
            titulo = row["titulo"],
            autor = row["autor"],
            disponible = row["disponible"]
        )

    def registrar(self, libro: Libro) -> int:
        """Crea un libro nuevo en la base de datos."""
        conexion = obtener_conexion()
        cursor = conexion.cursor()

        cursor.execute(
            """INSERT INTO libros (titulo, autor, disponible) VALUES (?, ? ,?)""",
            (libro.titulo, libro.autor, libro.disponible,)
        )

        conexion.commit()
        nuevo_id = cursor.lastrowid
        conexion.close()
        return nuevo_id

    def listar_uno(self, id_libro: int) -> Libro | None:
        """Lista un libro especifico de la base de datos."""
        conexion = obtener_conexion()

        fila = conexion.execute(
            """
            SELECT * FROM libros WHERE id = ?
            """,
            (id_libro,)
        ).fetchone()

        conexion.close()
        return self._mapear(fila) if fila else None

    def listar_todos(self) -> list[Libro]:
        """Lista todos los libros de la base de datos."""
        conexion = obtener_conexion()

        filas = conexion.execute(
            """
            SELECT * FROM libros
            """
        ).fetchall()

        conexion.close()
        return [self._mapear(f) for f in filas]

    def eliminar(self, id_libro: int) -> None:
        """Elimina un libro especifico de la base de datos."""
        conexion = obtener_conexion()

        conexion.execute(
            """DELETE FROM libros WHERE id = ?""",
            (id_libro,)
        )

        conexion.commit()
        conexion.close()
