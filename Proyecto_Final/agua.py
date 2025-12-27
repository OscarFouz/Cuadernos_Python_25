import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import gestion as gs
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

# Cambiar modo en pestaña agua
def cambiar_modo_agua(modo, frame_consulta, frame_nuevo):
    """
    Función: Alterna entre modo 'consulta' y 'nuevo' en la pestaña de agua.
    Parámetros:
        . modo: variable StringVar que indica el modo actual
        . frame_consulta: frame Tkinter para mostrar datos existentes
        . frame_nuevo: frame Tkinter para introducir nuevos datos
    Return:
        Sin retorno, actualiza la interfaz gráfica
    """
    if modo.get() == "consulta":
        frame_consulta.pack(pady=10)
        frame_nuevo.pack_forget()
    else:
        frame_consulta.pack_forget()
        frame_nuevo.pack(pady=10)

# Mostrar litros de agua
def mostrar_resumen_agua(combo_fechas, label_litros, usuario):
    """
    Función: Muestra el resumen de litros de agua consumidos en la fecha seleccionada.
    Parámetros:
        . combo_fechas: combobox con las fechas disponibles
        . label_litros: etiqueta para mostrar litros consumidos
        . usuario: objeto usuario con acceso a sus registros
    Return:
        Sin retorno, actualiza la etiqueta en la interfaz
    """
    fecha_sel = combo_fechas.get()
    registros = usuario.agua.buscar_por_dia(fecha_sel)
    # print(registros)
    if registros:
        _,_, fecha, litros = registros[0]
        label_litros.config(text=f'Litros: {litros}')
    else:
        label_litros.config(text="Litros: 0")

# Guardar nueva entrada de agua
def guardar_nuevo_agua(entry_fecha, entry_litros, usuario, conn, combo_fechas, label_litros):
    """
    Función: Guarda o actualiza un registro de agua en la base de datos.
    Parámetros:
        . entry_fecha: campo de entrada de fecha
        . entry_litros: campo de entrada de litros
        . usuario: objeto usuario
        . conn: conexión a la BBDD
        . combo_fechas: combobox de fechas para refrescar
        . label_litros: etiqueta para mostrar litros en consulta
    Return:
        Sin retorno, guarda en BD y actualiza interfaz
    """
    fecha = entry_fecha.get().strip()
    litros = entry_litros.get().strip()

    if not fecha or not litros:
        messagebox.showwarning('Aviso', 'Todos los campos son obligatorios.')
        return

    try:
        litros = float(litros)
    except ValueError:
        messagebox.showwarning('Aviso', 'Litros debe ser numérico.')
        return

    # comprobar si ya existe registro
    registros = usuario.agua.buscar_por_dia(fecha)
    if registros:
        actualizar = messagebox.askyesno('Confirmar', f'Ya existe registro para {fecha}. ¿Quieres actualizarlo?')
        if actualizar:
            usuario.agua.modifica_por_dia(fecha, litros)
            messagebox.showinfo('Actualizado', f'Registro de agua actualizado para {fecha}.')
        else:
            return
    else:
        usuario.agua.insertar(fecha, litros)
        messagebox.showinfo('Guardado', f'Entrada de agua guardada para {fecha}.')

    # refrescar combo fechas
    nuevas_fechas = gs.obtener_fechas_usuario(conn, 'agua', 'id_user_agua', usuario.id_user)
    combo_fechas['values'] = nuevas_fechas
    combo_fechas.current(len(nuevas_fechas)-1)
    mostrar_resumen_agua(combo_fechas, label_litros, usuario)

# Validar litros en tiempo real
def validar_y_actualizar_litros(entry_litros, label_litros, btn_guardar):
    """
    Función: Valida que los litros sean numéricos y actualiza la interfaz.
    Parámetros:
        . entry_litros: campo de entrada de litros
        . label_litros: etiqueta para mostrar mensajes de validación
        . btn_guardar: botón de guardar que se habilita/deshabilita
    Return:
        Sin retorno, actualiza etiqueta y estado del botón
    """
    litros = entry_litros.get().strip()

    if not litros:
        label_litros.config(text='Litros incorrectos, debe ser numérico', fg='red')
        btn_guardar.config(state='disabled')
        return

    try:
        litros = float(litros)
        label_litros.config(text=f'Litros: {litros}', fg='black')
        btn_guardar.config(state='normal')
    except ValueError:
        label_litros.config(text='Litros incorrectos, debe ser numérico', fg='red')
        btn_guardar.config(state='disabled')

# Resetear valores al entrar en modo nuevo
def limpia_nuevo(entry_fecha, entry_litros, label_litros, btn_guardar_nuevo):
    """
    Función: Reinicia los valores de los campos al modo inicial.
    Parámetros:
        . entry_fecha: campo de fecha
        . entry_litros: campo de litros
        . label_litros: etiqueta para litros
        . btn_guardar_nuevo: botón de guardar
    Return:
        Sin retorno, reinicia valores en la interfaz
    """
    entry_fecha.delete(0, tk.END)
    entry_fecha.insert(0, datetime.now().strftime('%Y-%m-%d'))
    entry_litros.delete(0, tk.END)
    entry_litros.insert(0, '0')
    label_litros.config(text="Litros: 0")
    btn_guardar_nuevo.config(state='normal')


def obtener_agua_ultimos_dias(conn, id_user, max_dias=7):
    """
    Función: Obtiene los últimos registros de agua de un usuario.
    Parámetros:
        . conn: conexión a la BBDD
        . id_user: identificador del usuario
        . max_dias: número máximo de días a recuperar (por defecto 7)
    Return:
        Lista de tuplas (fecha, cantidad_litros) en orden cronológico
    """
    cursor = conn.cursor()
    cursor.execute("""
        SELECT fecha, cantidad_litros
        FROM agua
        WHERE id_user_agua = ?
        ORDER BY fecha DESC
        LIMIT ?
    """, (id_user, max_dias))
    registros = cursor.fetchall()
    return registros[::-1] 

def obtener_arrays_agua(conn):
    """
    Función: Obtiene todas las cantidades de agua consumidas por usuarios activos.
    Parámetros:
        . conn: conexión a la BBDD
    Return:
        Diccionario {usuario: np.array(litros)}
    """
    cursor = conn.cursor()
    cursor.execute("""
        SELECT u.usuario, a.cantidad_litros
          FROM agua a, usuario u
         WHERE a.id_user_agua = u.id_user
           AND u.activo = 1
      ORDER BY u.usuario, a.fecha
    """)
    registros = cursor.fetchall()

    datos = {}
    for usuario, litros in registros:
        if usuario not in datos:
            datos[usuario] = []
        datos[usuario].append(litros)
  

    # convertir a arrays numpy
    for usuario in datos:
        datos[usuario] = np.array(datos[usuario])
    return datos

def mostrar_grafico_medias_agua(frame, conn):
    """
    Función: Genera gráfico con medias de litros de agua por usuario activo.
    Parámetros:
        . frame: frame donde se coloca el gráfico
        . conn: conexión a la BBDD
    Return:
        Sin retorno, pinta gráfico en la interfaz
    """
    datos = obtener_arrays_agua(conn)
    medias = {u: np.mean(valores) if len(valores) > 0 else 0 for u, valores in datos.items()}

    usuarios = list(medias.keys())
    litros_medias = list(medias.values())

    fig, ax = plt.subplots(figsize=(6,4))
    ax.bar(usuarios, litros_medias, color='blue')
    ax.set_title('Media de litros de agua (usuarios activos)')
    ax.set_ylabel('Litros')
    ax.tick_params(axis='x', rotation=30)

    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack(side='top', fill='both', expand=True)    
