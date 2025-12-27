import os
from pathlib import Path
import sqlite3
# import bcrypt
import acceso as ac
import numpy as np
from datetime import datetime, timedelta

def carga_ruta(archivo):
    # Obtiene el directorio actual
    dir_actual = Path(__file__).parent
    # Se genera la ruta (en este caso, directamente en la carpeta del proyecto)
    ruta = dir_actual / archivo
    # print(ruta)
    return ruta

def carga_db_path(archivo):
    # Se usa carga_ruta para obtener la ruta de la base de datos
    db_path = carga_ruta(archivo)
    return db_path

def inicia_db(db_path):
    # Conexión con la base de datos
    conn = sqlite3.connect(db_path, check_same_thread=False)
    return conn

# Validación de existencia de tabla en la BBDD
def existe_tabla(nombre_tabla, conn):
        cursor = conn.cursor()
        cursor.execute("""
            SELECT name 
            FROM sqlite_master 
            WHERE type='table' AND name=?;
        """, (nombre_tabla,))
        return cursor.fetchone() is not None


# Creación de tablas 
def crear_tabla_usuario(conn):
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuario(
            id_user INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT UNIQUE,
            password BLOB,
            acceso INTEGER DEFAULT 0,
            activo INTEGER DEFAULT 1
        )
    """)
    conn.commit()


def crear_tabla_acceso(conn):
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS acceso(
            id_acceso INTEGER PRIMARY KEY AUTOINCREMENT,
            acceso TEXT UNIQUE,
            FOREIGN KEY(id_acceso) REFERENCES usuario(id_user) 
        )
    """)
    conn.commit()


def crear_tabla_agua(conn):
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS agua (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_user_agua INTEGER NOT NULL,
            fecha TEXT NOT NULL,
            cantidad_litros REAL,
            FOREIGN KEY(id_user_agua) REFERENCES usuario(id_user) 
        )
        """)
        conn.commit()

def crear_tabla_ejercicio(conn):
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS ejercicio (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_user_ejer INTEGER NOT NULL,
            fecha TEXT NOT NULL,
            id_actividad TEXT,
            duracion_minutos INTEGER,
            id_intensidad TEXT,
            FOREIGN KEY(id_user_ejer) REFERENCES usuario(id_user) ,
            FOREIGN KEY(id_actividad) REFERENCES actividades(id_actividad),
            FOREIGN KEY(id_intensidad) REFERENCES intensidad(id_intensidad) 
        )
        """)
        conn.commit()

def crear_tabla_actividad(conn):
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS actividad (
            id_actividad INTEGER PRIMARY KEY AUTOINCREMENT,
            actividad TEXT
        )
        """)


def crear_tabla_intensidad(conn):
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS intensidad (
            id_intensidad INTEGER PRIMARY KEY AUTOINCREMENT,
            intensidad TEXT
        )
        """)

def crear_tabla_calidad(conn):
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS calidad (
            id_calidad INTEGER PRIMARY KEY AUTOINCREMENT,
            calidad TEXT
        )
        """)

def crear_tabla_suenyo(conn):
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS suenyo (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_user_suenyo INTEGER NOT NULL,
            fecha TEXT NOT NULL,  
            horas REAL,
            id_calidad TEXT,
            FOREIGN KEY(id_user_suenyo) REFERENCES usuario(id_user)  
            FOREIGN KEY(id_calidad) REFERENCES calidad(id_calidad)                                                       
        )
        """)
        conn.commit()

def crear_tabla_paso(conn):
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS paso (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_user_paso INTEGER NOT NULL,
            fecha TEXT NOT NULL, 
            pasos INTEGER,
            distancia INTEGER,
            FOREIGN KEY(id_user_paso) REFERENCES usuario(id_user)
        )                
    """)
        conn.commit()


# Inserción de valores de tablas de gestión
def insertar_valores_actividad(conn):
    cursor = conn.cursor()
    valores = ['Andar', 'Correr', 'Futbol','Tenis', 'Bicicleta', 'Petanca','Yoga']
	
    cursor.executemany("INSERT INTO actividad (actividad) VALUES (?)", [(v,) for v in valores])
 
def insertar_valores_calidad(conn):
    cursor = conn.cursor()
    valores = ['Buena', 'Regular', 'Mala']

    cursor.executemany("INSERT INTO calidad (calidad) VALUES (?)", [(v,) for v in valores])

def insertar_valores_intensidad(conn):
    cursor = conn.cursor()
    valores = ['Baja', 'Moderada', 'Media', 'Alta', 'Extrema']

    cursor.executemany("INSERT INTO intensidad (intensidad) VALUES (?)", [(v,) for v in valores])

def insertar_valores_acceso(conn):
    cursor = conn.cursor()
    valores = ['Total', 'Individual']

    cursor.executemany("INSERT INTO acceso (acceso) VALUES (?)", [(v,) for v in valores])
    conn.commit()


def insertar_valores_usuario(conn):
    usuarios = [
        ('master', 'master', 1, 1),     # usuario = master, password = 'master'
        ('usuario1', 'usuario1', 0, 1), # usuario normal activo
        ('usuario2', 'usuario2', 0, 1), # usuario normal activo
        ('usuario3', 'usuario3', 0, 0)  # usuario normal inactivo
    ]

    for usuario, password, acceso, activo in usuarios:
        # print(f'Registrando usuario: {usuario}')
        ac.registrar_usuario(usuario, password, conn, acceso, activo)

def busca_id_usuario(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT id_user FROM usuario where activo = 1")  # solo traemos el id
    usuarios = cursor.fetchall()
    return usuarios
     
def insertar_pasos(conn):
    cursor = conn.cursor()
    usuarios = busca_id_usuario(conn)

    registros = []
    hoy = datetime.now().date()  # fecha actual sin hora
    ayer = hoy - timedelta(days=1) 

    for usu in usuarios:
        id_user = usu[0]
        # bucle para los últimos 7 días
        for i in range(7):
            fecha = (ayer - timedelta(days=i)).strftime("%Y-%m-%d")
            pasos = int(np.random.randint(1, 15000))   # número aleatorio de pasos
            distancia = round((pasos * 0.8)/1000, 2)            # distancia en km si un paso tiene 80 cm
            registros.append((id_user, fecha, pasos, distancia))

    cursor.executemany(
        "INSERT INTO paso (id_user_paso, fecha, pasos, distancia) VALUES (?,?,?,?)",
        registros
    )
    conn.commit()

def insertar_agua(conn):
    cursor = conn.cursor()
    usuarios =     usuarios = busca_id_usuario(conn)

    registros = []
    hoy = datetime.now().date()  # fecha actual sin hora
    ayer = hoy - timedelta(days=1) 

    for usu in usuarios:
        id_user = usu[0]
        # bucle para los últimos 7 días
        for i in range(7):
            fecha = (ayer - timedelta(days=i)).strftime("%Y-%m-%d")
            cantidad_litros = round(float(np.random.uniform(0, 2)),2)   # número aleatorio de litros
            registros.append((id_user, fecha, cantidad_litros))

    cursor.executemany(
        "INSERT INTO agua (id_user_agua, fecha, cantidad_litros) VALUES (?,?,?)",
        registros
    )
    conn.commit()

def insertar_suenyo(conn):
    cursor = conn.cursor()
    usuarios =     usuarios = busca_id_usuario(conn)

    registros = []
    hoy = datetime.now().date()  # fecha actual sin hora
    ayer = hoy - timedelta(days=1) 
    
    for usu in usuarios:
        id_user = usu[0]
        # bucle para los últimos 7 días
        for i in range(7):
            fecha = (ayer - timedelta(days=i)).strftime("%Y-%m-%d")
            horas = int(np.random.randint(0, 16))  # número aleatorio de horas
            calidad = int(np.random.randint(1, 4))  # id_calidad aleatorio entre 1 y 3
            registros.append((id_user, fecha, horas, calidad))

    cursor.executemany(
        "INSERT INTO suenyo (id_user_suenyo, fecha, horas,id_calidad) VALUES (?,?,?,?)",
        registros
    )
    conn.commit()


def insertar_ejercicio(conn):
    cursor = conn.cursor()
    usuarios =     usuarios = busca_id_usuario(conn)

    registros = []
    hoy = datetime.now().date()  # fecha actual sin hora
    ayer = hoy - timedelta(days=1) 

    for usu in usuarios:
        id_user = usu[0]
        # bucle para los últimos 7 días
        for i in range(7):
            fecha = (ayer - timedelta(days=i)).strftime("%Y-%m-%d")
            id_actividad = int(np.random.randint(1, 8))  # id_calidad aleatorio entre 1 y 7
            duracion_minutos = int(np.random.randint(1, 241))  # id_calidad aleatorio entre 1 y 74 horas
            id_intensidad = int(np.random.randint(1, 6))  # id_calidad aleatorio entre 1 y 5
            registros.append((id_user, fecha,  id_actividad, duracion_minutos, id_intensidad))

    cursor.executemany(
        "INSERT INTO ejercicio (id_user_ejer, fecha, id_actividad, duracion_minutos, id_intensidad) VALUES (?,?,?,?,?)",
        registros
    )
    conn.commit()
          
      