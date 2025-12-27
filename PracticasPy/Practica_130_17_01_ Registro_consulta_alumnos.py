'''
1 Registro y consulta de alumnos

Crea un programa que gestione una base de datos de alumnos.

Debe permitir:

1. Crear la tabla `alumnos` (id, nombre, edad, curso).
2. Insertar nuevos alumnos.
3. Mostrar todos los registros.
4. Consultar los alumnos de un curso determinado.
'''
# imports
import sqlite3  # Importamos el módulo sqlite3, que permite trabajar con bases de datos SQLite desde Python
import os


#funciones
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

def inserta():        
    nombre = input('\nIntroduzca el nombre del nuevo alumno: ')
    edad = input('\nIntroduzca la edad del nuevo alumno: ')
    curso = input('\nIntroduzca el curso del nuevo alumno: ')
    alumno = [(nombre,edad,curso)]
    # Insertamos varios registros de golpe usando parámetros (evita inyección en la inserción)
    cursor.executemany("INSERT INTO alumnos (nombre, edad, curso) VALUES (?, ?, ?)", alumno)
    conexion.commit() 
    print(f'\nEl nuevo alumno {alumno} se ha inscrito correctamente')

def busca():
    cursor.execute("SELECT * FROM alumnos")
   

    for fila in cursor.fetchall():
            print(fila)

    # resultados = cursor.fetchall()
    # # Mostrar los resultados o un mensaje si no se encuentra nada
    # if resultados:                   # Si la lista no está vacía...
    #     for r in resultados:          # Recorremos cada resultado (tupla con los datos del contacto)
    #         print(r)                  # Mostramos los datos por pantalla
    # else:
    #     print("No se encontraron resultados")  # Mensaje si no hay coincidencias     

def busca_por_curso():
    cursor.execute("select distinct curso from alumnos order by curso")
    consulta = cursor.fetchall()
    cursos = []

    # Extraer solo el primer elemento de cada tupla
    cursos = [c[0] for c in consulta]
    # Unirlos en una cadena con comas y comillas simples
    cursos_str = ",".join(f"'{c}'" for c in cursos)
    
    curso = input(f'\nIntroduir un d\'aquest cursos {cursos}: ')

    cursor.execute("SELECT * FROM alumnos WHERE curso = ?", (curso,))
    resultados = cursor.fetchall()
    # Mostrar los resultados o un mensaje si no se encuentra nada
    if resultados:                   # Si la lista no está vacía...
        for r in resultados:          # Recorremos cada resultado (tupla con los datos del contacto)
            print(r)                  # Mostramos los datos por pantalla
    else:
        print("No se encontraron resultados")  # Mensaje si no hay coincidencias          

# Variables
# Lista de carga inicial para tener datos 
alumnos = [("ana", "12","1A"), ("carlos","12","1B"), ("marta","12","1A"), ("joan","13","2A"), ("nil","13","2A"), ("lia","13","2B")]
# Lista para montar menú
menu = ["Nuevo alumno","Consulta alumnos","Consulta alumnos por curso","Salir"]
titlo = "Gestión alumnos"
control = True          

# BBDD
# Conectar (crea el archivo si no existe)
conexion = sqlite3.connect("alumnos.db")  # Conectamos con la base de datos "agenda.db".
                                          # Si el archivo no existe, se crea automáticamente en la carpeta del proyecto.

# Crear cursor
cursor = conexion.cursor()  # Creamos un cursor, que es el objeto que nos permite ejecutar sentencias SQL (CREATE, INSERT, SELECT...)
# Crear tabla
cursor.execute("DROP TABLE IF EXISTS alumnos")
cursor.execute("""            
CREATE TABLE IF NOT EXISTS alumnos (  
    id INTEGER PRIMARY KEY AUTOINCREMENT,  
    nombre TEXT NOT NULL,                  
    edad TEXT,                         
    curso TEXT                            
)
""")
# Confirmar cambios
conexion.commit() 


# Carga inicial de datos
# Se borran datos antiguos para enmpezar programa
cursor.execute("delete from alumnos")
conexion.commit() 
# Insertamos varios registros de golpe usando parámetros (evita inyección en la inserción)
cursor.executemany("INSERT INTO alumnos (nombre, edad, curso) VALUES (?, ?, ?)", alumnos)
conexion.commit() 


# Programa principal
while control:
    pinta_menu_lista(titlo,menu)
    opcion = input("\nSeleccione la opción deseada: ")

    borra()

    match opcion:
        case '1':
            inserta()
        case '2':
            busca()
        case '3':
            busca_por_curso()
        case '4':
            conexion.close()
            control = False
            print ('\nHa salido de la gestión de alumnos')
        case _:
              print(f'\nLa opción  {opcion} no está contemplada en el menú')



