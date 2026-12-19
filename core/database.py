"""Crea las tablas 'libro' y 'prestamo' en SQLite."""

import sqlite3

DB_NOMBRE = "libreria.db"

def obtener_conexion():
    """Retorna la conexión a la base de datos."""

    conexion = sqlite3.connect(DB_NOMBRE)
    conexion.execute("PRAGMA foreign_keys = OFF ")
    conexion.row_factory = sqlite3.Row
    return conexion

def inicializar_base_de_datos():
    """Crea las tablas de la base de datos si estas aún no existen."""

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS libros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT UNIQUE NOT NULL,
            autor TEXT NOT NULL,
            disponible INTEGER NOT NULL DEFAULT 1
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS prestamos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_libro INTEGER,
            nombre_persona TEXT NOT NULL,
            fecha_prestamo TEXT NOT NULL,
            FOREIGN KEY (id_libro) REFERENCES libros(id)
        )
    """)

    conexion.commit()
    conexion.close()
    print("Base de datos inicializada con exito.")
