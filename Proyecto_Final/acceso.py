import sqlite3,bcrypt,os, getpass 
import tkinter as tk
from tkinter import messagebox
import gestion as gs
import clases as cl

# insert usuario con hash
def registrar_usuario(usuario, password, conn, acceso=1, activo=0):
    """
    Función: Registra un nuevo usuario en la base de datos con contraseña encriptada (bcrypt).
    Parámetros:
        . usuario: nombre del usuario (str)
        . password: contraseña en texto plano (str)
        . conn: conexión a la BBDD
        . acceso: nivel de acceso (int, por defecto 1)
        . activo: estado de actividad (int, por defecto 0)
    Return:
        Sin retorno, inserta en BD y muestra mensajes en la interfaz
    """
    try:
        print(usuario)
        print(password)
        print(acceso)
        print(activo)
        cursor = conn.cursor()
        hashead = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
        cursor.execute(
            'INSERT INTO usuario (usuario, password, acceso, activo) VALUES (?, ?, ?, ?)',
            (usuario, hashead, acceso, activo)
        )
        conn.commit()
        messagebox.showinfo('Entrada usuarios',f'Usuario {usuario} registrado correctamente.')
    except sqlite3.IntegrityError:
        messagebox.showwarning('Entrada usuarios',f'El usuario {usuario} ya está registrado.')

# update usuario con hash
def modificar_usuario(id_user, usuario, password, acceso, activo, conn):
    """
    Función: Modifica los datos de un usuario existente en la base de datos.
    Parámetros:
        . id_user: identificador del usuario (int)
        . usuario: nombre del usuario (str)
        . password: contraseña en texto plano o marcador '********' (str)
        . acceso: nivel de acceso (int)
        . activo: estado de actividad (int)
        . conn: conexión a la BBDD
    Return:
        Sin retorno, actualiza en BD y muestra mensajes en la interfaz
    """
    cursor = conn.cursor()
    if password == '********' or password.strip() == '':
        # No cambiar la contraseña, solo actualizar otros campos
        cursor.execute("""
            UPDATE usuario 
            SET usuario=?, acceso=?, activo=? 
            WHERE id_user=?
        """, (usuario, acceso, activo, id_user))
    else:
        # Cambiar también la contraseña
        hashead = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
        cursor.execute("""
            UPDATE usuario 
            SET usuario=?, password=?, acceso=?, activo=? 
            WHERE id_user=?
        """, (usuario, hashead, acceso, activo, id_user))
        conn.commit()
        messagebox.showinfo('Entrada usuarios', f'Usuario {usuario} actualizado correctamente.')

# cambio modo guardar
def cambiar_modo(modo, combo_usuarios, entry_usuario, entry_password, combo_acceso, combo_activo, usuario, conn):
    """
    Función: Alterna entre modo 'modificar' y 'nuevo' en la gestión de usuarios.
    Parámetros:
        . modo: variable StringVar que indica el modo actual
        . combo_usuarios: combobox con lista de usuarios
        . entry_usuario: campo de entrada para nombre de usuario
        . entry_password: campo de entrada para contraseña
        . combo_acceso: combobox para nivel de acceso
        . combo_activo: combobox para estado activo
        . usuario: objeto Usuario en memoria
        . conn: conexión a la BBDD
    Return:
        Sin retorno, actualiza interfaz y carga datos si corresponde
    """
    if modo.get() == 'modificar':
        combo_usuarios.config(state="readonly")
        usuarios = obtener_usuarios(conn)
        if usuarios:
            combo_usuarios['values'] = [row[1] for row in usuarios]
            combo_usuarios.current(0)
            nombre_sel = combo_usuarios.get()
            id_sel = {row[1]: row[0] for row in usuarios}[nombre_sel]
            cargar_datos_usuario(id_sel, entry_usuario, entry_password, combo_acceso, combo_activo, usuario, conn)
        # El usuario no se debe cambiar en el update
        entry_usuario.config(state="readonly")
    else:
        combo_usuarios.config(state='disabled')
        # nombre editable y se borran valores de usuario y password
        entry_usuario.config(state="normal")
        entry_usuario.delete(0, tk.END)
        entry_password.delete(0, tk.END)
        combo_acceso.set('0 - sin acceso')
        combo_activo.set('1 - Activo')
        usuario.id_user = None
        usuario.acceso = 0


# Guardar según modo ---
def guardar_general(modo, usuario_obj, entry_usuario, entry_password, combo_acceso, combo_activo, combo_usuarios, conn):
    """
    Función: Guarda un usuario nuevo o modifica uno existente según el modo.
    Parámetros:
        . modo: variable StringVar que indica si es 'modificar' o 'nuevo'
        . usuario_obj: objeto Usuario en memoria
        . entry_usuario: campo de entrada para nombre de usuario
        . entry_password: campo de entrada para contraseña
        . combo_acceso: combobox para nivel de acceso
        . combo_activo: combobox para estado activo
        . combo_usuarios: combobox con lista de usuarios
        . conn: conexión a la BBDD
    Return:
        Sin retorno, guarda en BD y refresca lista de usuarios
    """
     # Validación de campos obligatorios
    if not entry_usuario.get().strip():
        messagebox.showwarning('Aviso', 'El campo Usuario debe estar informado.')
        entry_usuario.focus_set()
        return

    if not entry_password.get().strip():
        messagebox.showwarning('Aviso', 'El campo Password debe estar informado.')
        entry_password.focus_set()
        return   
    
    if modo.get() == 'modificar' and usuario_obj.id_user:
        modificar_usuario(usuario_obj.id_user,
                        entry_usuario.get(),
                        entry_password.get(),
                        int(combo_acceso.get().split()[0]),
                        int(combo_activo.get().split()[0]),
                        conn)
    else:
        print(entry_usuario.get())
        print(entry_password.get())
        print(int(combo_acceso.get().split()[0]))
        print(int(combo_activo.get().split()[0]))
        

        registrar_usuario(entry_usuario.get(),
                  entry_password.get(),
                  conn,
                  int(combo_acceso.get().split()[0]),
                  int(combo_activo.get().split()[0]))
    # refrescar combo usuarios
    combo_usuarios['values'] = [row[1] for row in obtener_usuarios(conn)]

 
def obtener_usuarios(conn):
    """
    Función: Obtiene todos los usuarios registrados en la base de datos.
    Parámetros:
        . conn: conexión a la BBDD
    Return:
        Lista de tuplas (id_user, usuario)
    """
    cursor = conn.cursor()
    cursor.execute("SELECT id_user, usuario FROM usuario")
    return cursor.fetchall()

def obtener_datos_usuario(id_user, conn):
    """
    Función: Obtiene los datos de un usuario específico.
    Parámetros:
        . id_user: identificador del usuario (int)
        . conn: conexión a la BBDD
    Return:
        Tupla (usuario, password, acceso, activo) o None si no existe
    """
    cursor = conn.cursor()
    cursor.execute("SELECT usuario, password, acceso, activo FROM usuario WHERE id_user=?", (id_user,))
    return cursor.fetchone()

# --- Función para cargar datos en los widgets ---
def cargar_datos_usuario(id_user, entry_usuario, entry_password, combo_acceso, combo_activo, usuario, conn):
    """
    Función: Carga los datos de un usuario en los widgets de la interfaz.
    Parámetros:
        . id_user: identificador del usuario (int)
        . entry_usuario: campo de entrada para nombre de usuario
        . entry_password: campo de entrada para contraseña
        . combo_acceso: combobox para nivel de acceso
        . combo_activo: combobox para estado activo
        . usuario: objeto Usuario en memoria
        . conn: conexión a la BBDD
    Return:
        Sin retorno, actualiza interfaz y objeto Usuario
    """
    fila = obtener_datos_usuario(id_user, conn)
    if fila:
        usuario_nombre, password, acceso, activo = fila

        # Mostrar datos en los widgets
        entry_usuario.delete(0, tk.END)
        entry_usuario.insert(0, usuario_nombre)

        entry_password.delete(0, tk.END)
        # En lugar de mostrar el hash, ponemos un marcador
        entry_password.insert(0, '********')

        combo_acceso.set(f"{acceso} - {'acceso usuarios' if acceso==1 else 'sin acceso'}")
        combo_activo.set(f"{activo} - {'Activo' if activo==1 else 'No activo'}")

        # Actualizar objeto Usuario en memoria
        usuario.id_user = id_user
        usuario.acceso = acceso

def verificar(usuario, password, conn):
    """
    Función: Verifica si un usuario y contraseña son correctos.
    Parámetros:
        . usuario: nombre del usuario (str)
        . password: contraseña en texto plano (str)
        . conn: conexión a la BBDD
    Return:
        True si la contraseña coincide y el usuario está activo, False en caso contrario
    """
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM usuario WHERE usuario = ? and activo = 1", (usuario,))
    fila = cursor.fetchone()
    if fila:
        return bcrypt.checkpw(password.encode(), fila[0])
    else:
        return False


def intentar_login(entry_usuario, entry_password, root, conn):
    """
    Función: Intenta iniciar sesión con los datos introducidos.
    Parámetros:
        . entry_usuario: campo de entrada para nombre de usuario
        . entry_password: campo de entrada para contraseña
        . root: ventana Tkinter principal
        . conn: conexión a la BBDD
    Return:
        Sin retorno, abre la aplicación principal si el login es correcto
    """
    usuario = entry_usuario.get()
    password = entry_password.get()
    if verificar(usuario, password, conn):
        cursor = conn.cursor()
        cursor.execute("SELECT id_user, acceso FROM usuario WHERE usuario=? and activo = 1", (usuario,))
        fila = cursor.fetchone()
        if fila:
            id_user, acceso = fila
            # Crear objeto Usuario con acceso
            usu_obj = cl.Usuario(conn, id_user, acceso)

            root.destroy()
            gs.p_principal(conn, usu_obj)
    else:
        messagebox.showerror('Acceso denegado', 'Usuario o contraseña incorrectos')

            

def p_acceso(conn):
    """
    Función: Lanza la ventana de login para acceder a la aplicación.
    Parámetros:
        . conn: conexión a la BBDD
    Return:
        Sin retorno, ejecuta el bucle principal de Tkinter
    """
    root = tk.Tk()
    root.title('Login')
    root.geometry('300x300')

    tk.Label(root, text='Usuario:').pack(pady=5)
    entry_usuario = tk.Entry(root)
    entry_usuario.pack(pady=5)

    tk.Label(root, text='Password:').pack(pady=5)
    entry_password = tk.Entry(root, show='*')
    entry_password.pack(pady=5)

# Botones de login y salir
    tk.Button(root, text='Login',command=lambda: intentar_login(entry_usuario, entry_password, root, conn)).pack(pady=10)
    tk.Button(root, text='Salir', command=root.destroy).pack(pady=5)

    # Aquí se lanza la ventana
    root.mainloop()
