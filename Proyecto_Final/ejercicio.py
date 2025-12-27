
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import gestion as gs
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

def obtener_intensidades(conn):
    """
    Función: Obtiene todas las intensidades registradas en la tabla 'intensidad'.
    Parámetros:
        . conn: conexión a la BBDD
    Return:
        Lista de intensidades (str) disponibles en la tabla
    """
    cursor = conn.cursor()
    cursor.execute('SELECT intensidad FROM intensidad')
    resultados = cursor.fetchall()
    return [r[0] for r in resultados]

def obtener_actividades(conn):
    """
    Función: Obtiene todas las actividades registradas en la tabla 'actividad'.
    Parámetros:
        . conn: conexión a la BBDD
    Return:
        Lista de actividades (str) disponibles en la tabla
    """    
    cursor = conn.cursor()
    cursor.execute('SELECT actividad FROM actividad')
    resultados = cursor.fetchall()
    return [r[0] for r in resultados]

def obtener_id_intensidad(conn, intensidad):
    """
    Función: Devuelve el identificador único de una intensidad.
    Parámetros:
        . conn: conexión a la BBDD
        . intensidad: nombre de la intensidad (str)
    Return:
        ID de la intensidad (int) si existe, None en caso contrario
    """
    cursor = conn.cursor()
    cursor.execute('SELECT id_intensidad FROM intensidad WHERE intensidad=?', (intensidad,))
    res = cursor.fetchone()
    return res[0] if res else None

def obtener_id_actividad(conn, actividad):
    """
    Función: Devuelve el identificador único de una actividad.
    Parámetros:
        . conn: conexión a la BBDD
        . actividad: nombre de la actividad (str)
    Return:
        ID de la actividad (int) si existe, None en caso contrario
    """
    cursor = conn.cursor()
    cursor.execute('SELECT id_actividad FROM actividad WHERE actividad=?', (actividad,))
    res = cursor.fetchone()
    return res[0] if res else None

def cambiar_modo_ejercicio(modo, frame_consulta, frame_nuevo,
                           label_duracion_consulta=None,
                           label_actividad_consulta=None,
                           label_intensidad_consulta=None):
    """
    Función: Alterna entre modo 'consulta' y 'nuevo' en la pestaña de ejercicio.
    Parámetros:
        . modo: variable StringVar que indica el modo actual
        . frame_consulta: frame Tkinter para mostrar datos existentes
        . frame_nuevo: frame Tkinter para introducir nuevos datos
        . label_duracion_consulta: etiqueta opcional para duración
        . label_actividad_consulta: etiqueta opcional para actividad
        . label_intensidad_consulta: etiqueta opcional para intensidad
    Return:
        Sin retorno, actualiza la interfaz gráfica
    """
    if modo.get() == 'consulta':
        frame_consulta.pack(pady=10)
        frame_nuevo.pack_forget()
        if label_duracion_consulta:
            label_duracion_consulta.pack(pady=5)
        if label_actividad_consulta:
            label_actividad_consulta.pack(pady=5)
        if label_intensidad_consulta:
            label_intensidad_consulta.pack(pady=5)
    else:
        frame_consulta.pack_forget()
        frame_nuevo.pack(pady=10)
        if label_duracion_consulta:
            label_duracion_consulta.pack_forget()
        if label_actividad_consulta:
            label_actividad_consulta.pack_forget()
        if label_intensidad_consulta:
            label_intensidad_consulta.pack_forget()

def mostrar_resumen_ejercicio(combo_fechas, label_duracion, label_actividad, label_intensidad, usuario):
    """
    Función: Muestra el resumen de ejercicio para la fecha seleccionada.
    Parámetros:
        . combo_fechas: combobox con las fechas disponibles
        . label_duracion: etiqueta para mostrar duración
        . label_actividad: etiqueta para mostrar actividad
        . label_intensidad: etiqueta para mostrar intensidad
        . usuario: objeto usuario con acceso a sus registros
    Return:
        Sin retorno, actualiza las etiquetas en la interfaz
    """
    fecha_sel = combo_fechas.get()
    registros = usuario.ejercicio.buscar_por_dia(fecha_sel)
    # Esperado: [(id, id_user, fecha, duracion, id_actividad, actividad, id_intensidad, intensidad)]
    if registros:
        _, _, fecha, duracion, _, actividad, _, intensidad = registros[0]
        label_duracion.config(text=f'Duración: {duracion} min')
        label_actividad.config(text=f'Actividad: {actividad}')
        label_intensidad.config(text=f'Intensidad: {intensidad}')
    else:
        label_duracion.config(text='Duración: 0 min')
        label_actividad.config(text='Actividad: -')
        label_intensidad.config(text='Intensidad: -')

def guardar_nuevo_ejercicio(entry_fecha, combo_actividad, entry_duracion, combo_intensidad,
                            usuario, conn, combo_fechas,
                            label_duracion_consulta, label_actividad_consulta, label_intensidad_consulta):
    """
    Función: Guarda o actualiza un registro de ejercicio en la base de datos.
    Parámetros:
        . entry_fecha: campo de entrada de fecha
        . combo_actividad: combobox con actividades
        . entry_duracion: campo de entrada de duración
        . combo_intensidad: combobox con intensidades
        . usuario: objeto usuario
        . conn: conexión a la BBDD
        . combo_fechas: combobox de fechas para refrescar
        . label_duracion_consulta: etiqueta para duración en consulta
        . label_actividad_consulta: etiqueta para actividad en consulta
        . label_intensidad_consulta: etiqueta para intensidad en consulta
    Return:
        Sin retorno, guarda en BD y actualiza interfaz
    """
    fecha = entry_fecha.get().strip()
    actividad = combo_actividad.get().strip()
    intensidad = combo_intensidad.get().strip()
    duracion = entry_duracion.get().strip()

    if not fecha or not actividad or not intensidad or not duracion:
        messagebox.showwarning('Aviso', 'Todos los campos son obligatorios.')
        return

    try:
        duracion_min = int(duracion)
        if duracion_min < 0:
            raise ValueError
    except ValueError:
        messagebox.showwarning('Aviso', 'Duración debe ser un entero no negativo.')
        return

    id_act = obtener_id_actividad(conn, actividad)
    id_int = obtener_id_intensidad(conn, intensidad)
    if id_act is None or id_int is None:
        messagebox.showwarning('Aviso', 'Actividad o intensidad no válidas.')
        return

    existentes = usuario.ejercicio.buscar_por_dia(fecha)
    if existentes:
        actualizar = messagebox.askyesno('Confirmar', f'Ya existe registro para {fecha}. ¿Quieres actualizarlo?')
        if actualizar:
            usuario.ejercicio.modifica_por_dia(fecha, id_act, duracion_min, id_int)
            messagebox.showinfo('Actualizado', f'Registro de ejercicio actualizado para {fecha}.')
        else:
            return
    else:
        usuario.ejercicio.insertar(fecha, id_act, duracion_min, id_int)
        messagebox.showinfo('Guardado', f'Entrada de ejercicio guardada para {fecha}.')

    nuevas_fechas = gs.obtener_fechas_usuario(conn, 'ejercicio', 'id_user_ejer', usuario.id_user)
    combo_fechas['values'] = nuevas_fechas
    combo_fechas.current(len(nuevas_fechas) - 1)
    mostrar_resumen_ejercicio(combo_fechas, label_duracion_consulta, label_actividad_consulta, label_intensidad_consulta, usuario)

def validar_y_actualizar_duracion(entry_duracion, label_duracion, btn_guardar):
    """
    Función: Valida que la duración sea un entero no negativo y actualiza la interfaz.
    Parámetros:
        . entry_duracion: campo de entrada de duración
        . label_duracion: etiqueta para mostrar mensajes de validación
        . btn_guardar: botón de guardar que se habilita/deshabilita
    Return:
        Sin retorno, actualiza etiqueta y estado del botón
    """
    valor = entry_duracion.get().strip()
    if not valor:
        label_duracion.config(text='Duración incorrecta, debe ser entero', fg='red')
        btn_guardar.config(state='disabled')
        return
    try:
        dur = int(valor)
        if dur < 0:
            raise ValueError
        label_duracion.config(text='', fg='black')
        btn_guardar.config(state='normal')
    except ValueError:
        label_duracion.config(text='Duración incorrecta, debe ser entero', fg='red')
        btn_guardar.config(state='disabled')

def limpia_nuevo(entry_fecha, combo_actividad, entry_duracion, combo_intensidad, btn_guardar_nuevo):
    """
    Función: Reinicia los valores de los campos al modo inicial.
    Parámetros:
        . entry_fecha: campo de fecha
        . combo_actividad: combobox de actividades
        . entry_duracion: campo de duración
        . combo_intensidad: combobox de intensidades
        . btn_guardar_nuevo: botón de guardar
    Return:
        Sin retorno, reinicia valores en la interfaz
    """
    entry_fecha.delete(0, tk.END)
    entry_fecha.insert(0, datetime.now().strftime('%Y-%m-%d'))

    entry_duracion.delete(0, tk.END)
    entry_duracion.insert(0, '0')

    if combo_actividad['values']:
        combo_actividad.current(0)
    else:
        combo_actividad.set('')

    if combo_intensidad['values']:
        combo_intensidad.current(0)
    else:
        combo_intensidad.set('')

    btn_guardar_nuevo.config(state='normal')


import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

def obtener_ejercicio_ultimos_dias(conn, id_user, max_dias=7):
    """
    Función: Obtiene los últimos registros de ejercicio de un usuario.
    Parámetros:
        . conn: conexión a la BBDD
        . id_user: identificador del usuario
        . max_dias: número máximo de días a recuperar (por defecto 7)
    Return:
        Lista de tuplas (fecha, duracion_minutos) en orden cronológico
    """
    cursor = conn.cursor()
    cursor.execute("""
        SELECT fecha, duracion_minutos
        FROM ejercicio
        WHERE id_user_ejer = ?
        ORDER BY fecha DESC
        LIMIT ?
    """, (id_user, max_dias))
    registros = cursor.fetchall()
    return registros[::-1]  # orden cronológico

def obtener_arrays_ejercicio(conn):
    """
    Función: Obtiene todas las duraciones de ejercicio de usuarios activos.
    Parámetros:
        . conn: conexión a la BBDD
    Return:
        Diccionario {usuario: np.array(duraciones)}
    """
    cursor = conn.cursor()
    cursor.execute("""
        SELECT u.usuario, e.duracion_minutos
          FROM ejercicio e, usuario u
         WHERE e.id_user_ejer = u.id_user
           AND u.activo = 1
      ORDER BY u.usuario, e.fecha
    """)
    registros = cursor.fetchall()

    datos = {}
    for usuario, duracion in registros:
        if usuario not in datos:
            datos[usuario] = []
        datos[usuario].append(duracion)

    for usuario in datos:
        datos[usuario] = np.array(datos[usuario])
    return datos

def mostrar_grafico_medias_ejercicio(frame, conn):
    """
    Función: Genera gráfico con medias de duración de ejercicio por usuario activo.
    Parámetros:
        . frame: frame donde se coloca el gráfico
        . conn: conexión a la BBDD
    Return:
        Sin retorno, pinta gráfico en la interfaz
    """
    datos = obtener_arrays_ejercicio(conn)
    medias = {u: np.mean(valores) if len(valores) > 0 else 0 for u, valores in datos.items()}

    usuarios = list(medias.keys())
    duraciones_medias = list(medias.values())

    fig, ax = plt.subplots(figsize=(6,4))
    ax.bar(usuarios, duraciones_medias, color='darkorange')
    ax.set_title('Media de duración de ejercicio (usuarios activos)')
    ax.set_ylabel('Minutos')
    ax.tick_params(axis='x', rotation=30)

    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack(side='top', fill='both', expand=True)

