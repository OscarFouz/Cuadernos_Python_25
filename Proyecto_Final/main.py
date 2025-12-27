#imports
import os
import sqlite3
import tkinter as tk
from tkinter import messagebox
import carga_inicial as ci
import gestion as gs
import acceso as acc


nombre_bd = "gestor_personal.db"

# Generación de datos iniciales para funcionamiento de la simulación
db_path = ci.carga_db_path(nombre_bd)
conn = ci.inicia_db(db_path)
#  conn.close()
# Carga inicial de datos para la aplicación
gs.carga_inicial(conn)

# Inicio aplicación
# Pantalla de login
acc.p_acceso(conn)
# acc. registrar(conn)


# Se cierra la conexión a BBDD
# conn.close()
