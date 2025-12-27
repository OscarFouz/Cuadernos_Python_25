'''
2 Control de inventario

Desarrolla un programa que controle un **inventario de productos** con SQLite.

Debe permitir:

1. Crear la tabla `productos` (id, nombre, cantidad, precio).
2. Añadir productos nuevos.
3. Mostrar productos con cantidad inferior a un número dado.
4. Calcular el valor total del inventario.
'''
# imports
import os
import sqlite3  # Importamos el módulo sqlite3, que permite trabajar con bases de datos SQLite desde Python

# Conectar BBDD (crea el archivo si no existe)
conexion = sqlite3.connect("productos.db")  # Conectamos con la base de datos "agenda.db".
                                         # Si el archivo no existe, se crea automáticamente en la carpeta del proyecto.
# Crear cursor
cursor = conexion.cursor()  # Creamos un cursor, que es el objeto que nos permite ejecutar sentencias SQL (CREATE, INSERT, SELECT...)
# Creació de taula
cursor.execute("DROP TABLE IF EXISTS productos")
cursor.execute("""            
CREATE TABLE IF NOT EXISTS productos (  
    id INTEGER PRIMARY KEY AUTOINCREMENT,  
    nombre TEXT NOT NULL,                  
    cantidad INTEGER,                         
    precio REAL                       
)
""")
# Confirmar cambios
conexion.commit()  

#carga inicial
# Se borra tabla
cursor.execute("DELETE FROM productos")
productes = [("platano", 65,1.2), ("manzana",60,3.2), ("uva",41,5.0), ("kiwi",251,2.4), ("pera",65,1.8), ("mandarina",541,0.9)]

# Insertamos varios registros de golpe usando parámetros (evita inyección en la inserción)
cursor.executemany("INSERT INTO productos (nombre, cantidad, precio) VALUES (?, ?, ?)", productes)
conexion.commit()  # Guardamos los cambios

# variables
control = True
lista = ['Afegir producte','Mostrar productes amb menys de X unitats','Calcular el valor total de l\'inventari','Sortir']
titulo = 'Inventari'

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
         
def afegir():
    nom = input('\nintroduir nom: ')
    cantitat = input('\nintroduir cantitat: ')
    preu = input('\nintroduir preu: ')
     # Insertar un registro
    cursor.execute("INSERT INTO productos (nombre, cantidad, precio) VALUES (?, ?, ?)", (nom, cantitat,preu))
    conexion.commit()

def mostrar():
    filtro = input('\nintrodueixi la quantitat per la qual es vol filtrar:')
    cursor.execute("select * from productos where cantidad < ?", (filtro,))

    resultados = cursor.fetchall()
    # Mostrar los resultados o un mensaje si no se encuentra nada
    if resultados:                   # Si la lista no está vacía...
        for r in resultados:          # Recorremos cada resultado (tupla con los datos del contacto)
            print(r)                  # Mostramos los datos por pantalla
    else:
        print("No se encontraron resultados")  # Mensaje si no hay coincidencias

def cal_inventari():
    cursor.execute("select sum(cantidad * precio) from productos")
    resultado = cursor.fetchone()
    valor = resultado[0]
    if valor is None:
        valor = 0  # Por si no hay productos
    print(f'El valor total del inventario es {valor:.2f}')
    

# programa 
while control:

    pinta_menu_lista(titulo,lista)

    opcion = input('\nIntroduzca la opción a ejecutar: ')
    borra()

    match opcion:
        case '1':
            afegir()
            pass
        case '2':
            mostrar()
        case '3':
            cal_inventari()
        case '4':
            control = False
            conexion.close() 
            print ('\nHa sortit del programa d\'inventari')
        case _:
            print(f'L\'opció {opcion} no està contemplada en el menú')
