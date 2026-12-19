"""Inserta datos de prueba en la base de datos"""

from core.database import obtener_conexion

def ejecutar_seed() -> None:
    """Ingresa 2 libros"""

    conexion = obtener_conexion()

    libros = [
        ("Todo Lo Que Nunca Fuimos", "Alice Kellen", 1),
        ("1984", "George Orwell", 1)
    ]

    print("Insertando datos iniciales...")

    try:
        cursor = conexion.cursor()
        cursor.executemany(
            """
            INSERT OR IGNORE INTO libros (titulo, autor, disponible)
            VALUES (?, ?, ?)
            """,
            libros
        )
        conexion.commit()
        print("Datos ingresados con exito!")
    except Exception:
        conexion.rollback()
        raise
    finally:
        conexion.close()

if __name__ == "__main__":
    ejecutar_seed()
