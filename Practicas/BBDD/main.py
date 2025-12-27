# imports 
import sqlite3,bcrypt,os, getpass 
# pip install bcrypt para instalar en casa

DB = 'usuarios_seguros.db'

def crear_tabla(db_path = None):
    ruta_db = db_path or DB
    with sqlite3.connect(ruta_db) as conexion:
        cursor = conexion.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    usuario TEXT UNIQUE,
                    passwore BLOB
                    )
            """)
        conexion.commit()


def registrar(usuario,password,db_path = None):
    ruta_db = db_path or DB
    crear_tabla(ruta_db)
    hashead = bcrypt.hashpw(password.encode(),bcrypt.gensalt())
    try:
        with sqlite3.connect(ruta_db) as conexion:
            cursor = conexion.cursor()
            cursor.execute("INSERT INTO usuarios (usuario,password) VALUES  (?,?)" , (usuario,hashead))
            conexion.commit()
            print(f'Usuario {usuario} registrado correctamente.')
    except sqlite3.IntegrityError:
        print(f'El usuario {usuario} ya está registrado')

def verificar(usuario,password,db_path = None):
        ruta_db = db_path or DB
        crear_tabla(ruta_db)
        with sqlite3.connect(ruta_db) as conexion:
            cursor = conexion.cursor()        
            cursor.execute("SELECT password FROM usuarios WHERE usuario = ?", (usuario,))
            fila = cursor.fetchone()
            if fila :
                return bcrypt.checkpw(password.encode(),fila[0])
            else:
                return False
            
def listar_usuarios(db_path = None):
        ruta_db = db_path or DB
        crear_tabla(ruta_db)
        with sqlite3.connect(ruta_db) as conexion:    
            cursor = conexion.cursor()        
            cursor.execute("SELECT id,usuario FROM usuarios ORDER BY id")             
            filas = cursor.fetchall()
            if filas:
                print(f'\n== LISTA DE USUARIOS REGISTRADOS ==')
                for id_,usuario in filas:
                    print(f'{id_},{usuario}')
            else:
                print('\n No hay usuarios registrados todavia')
        
def borrar_db():
    if os.path.exists(DB):
        print('\nEl programa borrará la BBDD y cerrará el programa')

        try:
            conexion = sqlite3.connect(DB)
            conexion.close()

            import subprocess
            import sys

            subprocess.run([sys.executable, "-c",f"import os; os.remove(r'{DB}')"])

            print(f'Base de datos borrada correctamente')
        except Exception as e:
            print(f'Error al borrar la Base de datos: {e} \n')
            import sys
            sys.exit()
    else:
        print('\nNo existe ninguna Base de datos para borrar')


def menu():
    print('''\n
            1.- Registrar usuarios
            2.- Login
            3.- Listar usuarios
            4.- Borrar BBDD
            5.- Crear Tabla
            6.- Salir                                 
        ''')

    opcion = input('\nOpcion: ')

    match opcion:
        case '1':
            usuario = input('Usuario: ')
            password = getpass.getpass('Contraseña: ')
            registrar (usuario,password)
        case '2':
            usuario = input('Usuario: ')
            password = getpass.getpass('Contraseña: ')
            if verificar(usuario,password):
                print('\nLogin correcto')
            else:
                print('\nUsuario o contraseña incorrecta')
        case '3':
            listar_usuarios()
        case '4':
            borrar_db()
        case '5':
            crear_tabla()
            print('\nBase de datos creada o verificada correctamente')
        case '6':
            print('\nSaliendo del programa')
        case __:
            print(f'La opción {opcion} no está entre las del menú')

        
if __name__== '__main__':
    crear_tabla()
    menu()