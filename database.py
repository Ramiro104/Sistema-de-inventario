import sqlite3
import os
import sys
from openpyxl import Workbook

APP_NAME = "SistemaInventario"

def obtener_ruta_db():
    appdata = os.getenv("LOCALAPPDATA")
    carpeta = os.path.join(appdata, APP_NAME)
    os.makedirs(carpeta, exist_ok=True)
    return os.path.join(carpeta, "inventario.db")

def conectar():
    return sqlite3.connect(obtener_ruta_db())

def crear_base_datos():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS equipos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            marca TEXT,
            serie TEXT,
            ubicacion TEXT,
            estado TEXT
        )
    """)

    conexion.commit()
    conexion.close()

def insertar_equipo(nombre, marca, serie, ubicacion, estado):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO equipos (nombre, marca, serie, ubicacion, estado)
        VALUES (?, ?, ?, ?, ?)
    """, (nombre, marca, serie, ubicacion, estado))

    conexion.commit()
    conexion.close()

def obtener_equipos():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM equipos")
    datos = cursor.fetchall()

    conexion.close()
    return datos

def eliminar_equipo(id_equipo):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM equipos WHERE id = ?", (id_equipo,))
    conexion.commit()
    conexion.close()

def actualizar_equipo(id_equipo, nombre, marca, serie, ubicacion, estado):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE equipos
        SET nombre = ?, marca = ?, serie = ?, ubicacion = ?, estado = ?
        WHERE id = ?
    """, (nombre, marca, serie, ubicacion, estado, id_equipo))

    conexion.commit()
    conexion.close()

def buscar_equipos(texto):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT * FROM equipos
        WHERE nombre LIKE ? OR marca LIKE ? OR serie LIKE ? 
        OR ubicacion LIKE ? OR estado LIKE ?
    """, (f"%{texto}%", f"%{texto}%", f"%{texto}%", f"%{texto}%", f"%{texto}%"))

    datos = cursor.fetchall()
    conexion.close()
    return datos

def exportar_a_excel():
    datos = obtener_equipos()

    libro = Workbook()
    hoja = libro.active
    hoja.title = "Inventario TI"

    hoja.append(["ID", "Nombre", "Marca", "Serie", "Ubicación", "Estado"])

    for fila in datos:
        hoja.append(fila)

    ruta_excel = os.path.join(os.path.expanduser("~"), "Desktop", "inventario_ti.xlsx")
    libro.save(ruta_excel)
