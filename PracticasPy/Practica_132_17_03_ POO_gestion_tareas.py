'''
Ejercicio 3 (versión POO)  Gestión de tareas pendientes

Implementa una aplicación en Python para gestionar tareas con y .

- Crear una base de datos tareas.db con la tabla:
     tareas(id INTEGER PRIMARY KEY, descripcion TEXT, estado TEXT)

- Crear una clase GestorTareas con los métodos:
    - crear_tabla()
    - agregar_tarea(descripcion)
    - completar_tarea(id_tarea)
    - mostrar_tareas()

- Añadir un menú interactivo para que el usuario pueda:
   - Añadir nuevas tareas
   - Marcar tareas como completadas
   - Ver todas las tareas
'''
# imports
import os
import sqlite3  # Importamos el módulo sqlite3, que permite trabajar con bases de datos SQLite desde Python

# clases
class Tarea:
    def __init__(self,db_name = "tareas"):
        self.db_name = db_name                    # Guardamos el nombre del archivo de base de datos
        self.conexion = sqlite3.connect(self.db_name)  # Conectamos con la base de datos (se crea si no existe)
        self.cursor = self.conexion.cursor()           # Creamos un cursor para ejecutar sentencias SQL

        self.cursor.execute("DROP TABLE IF EXISTS tareas")
        self.cursor.execute("""            
        CREATE TABLE IF NOT EXISTS tareas (  
            id INTEGER PRIMARY KEY AUTOINCREMENT,  
            descripcion TEXT NOT NULL,                  
            estado TEXT                    
        )
        """)
        # Confirmar cambios
        self.conexion.commit()          

    def afegir(self,descripcion,estado):   
        # Insertar un registro
        self.cursor.execute("INSERT INTO tareas (descripcion, estado) VALUES (?, ?)", (descripcion, estado))
        self.conexion.commit()

    def completar(self,descripcion):
        estado = 'completada'
        self.cursor.execute("select count(*) from tareas where descripcion = ? ",(descripcion,))
        resultado = self.cursor.fetchone()
        cuantos = resultado[0]
        print(f'hay {resultado} cuantos {cuantos}')

        if cuantos < 1:
            print(f'\nLa tarea {descripcion} se no existe en la BBDD')  # Mensaje final de error      
        else:
            self.cursor.execute("UPDATE tareas SET estado = ? WHERE descripcion = ?", (estado, descripcion))
            self.conexion.commit()
            print(f'\nLa tarea {descripcion} se actualizo al estado {estado}')  # Mensaje final de confirmación

    def ver(self):
        self.cursor.execute("SELECT * FROM tareas" )
        resultados = self.cursor.fetchall()  
        # Mostrar los resultados o un mensaje si no se encuentra nada
        if resultados: 
            for r in resultados:
                print(r) 
        else:
            print("No se encontraron resultados") 

    def carga_inicial(self,tarea):
        self.cursor.execute("delete from tareas")
        self.conexion.commit()  # Guardamos los cambios
        self.cursor.executemany("INSERT INTO tareas (descripcion, estado) VALUES ( ?, ?)", tarea)
        self.conexion.commit()  # Guardamos los cambios

    def cerrar(self):
        self.conexion.close()

# variables
control = True
lista = ['Añadir tarea','Completar tarea','Ver tareas','Sortir']
titulo = 'Gestión tareas pendientes'


#funcions
# Limpieza consola
def borra():
        if os.name == 'nt':
            os.system('cls')
        else:
            os.system('clear')

def pinta_menu_lista(titulo,listas = None):
        """
        Función que pinta en consola un menú
        Parametros:
            - título: string con el título del menú
            - lista: opciones de menú que serán pintados en pantalla
        Retorno
            - Sin retorno, hace print directo a consola
        """        
        
        if listas == None:
            listas = []

        print(f'\n\t{titulo}\n')  
        for indice , lista in enumerate(listas):
            print(f'\t{indice + 1}.- {lista} ')
        print('\n')  
             

# programa 
# lista carga inicial
tar = [("Crear menú", "pendiente"), ("Funciones","pendiente"), ("Clases","finalizada"), ("Cargas","En ejecución"), ("Mostrar","pendiente")]

gestor = Tarea()
gestor.carga_inicial(tar)

while control:
    pinta_menu_lista(titulo,lista)

    opcion = input('\nIntroduzca la opción a ejecutar: ')
    borra()

    match opcion:
        case '1':
            desc = input('\nIntroduce una nueva tarea: ')
            estado = input('\nIntroduce el estado de la tarea:')
            gestor.afegir(desc,estado)
        case '2':
            gestor.ver()
            desc = input('\nIntroduce la tarea completada: ')
            gestor.completar(desc)
        case '3':
            gestor.ver()
        case '4':
            control = False
            gestor.cerrar()
            print ('\nHa salido del gestor de tareas')
        case _:
            print(f'L\'opció {opcion} no està contemplada en el menú')












