import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import gestion as gs
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

def obtener_calidad_suenyo(conn):
    """
    Función: Obtiene todas las calidades de sueño registradas en la tabla 'calidad'.
    Parámetros:
        . conn: conexión a la BBDD
    Return:
        Lista de calidades (str) disponibles en la tabla
    """
    cursor = conn.cursor()
    cursor.execute("SELECT calidad FROM calidad")
    resultados = cursor.fetchall()
    return [r[0] for r in resultados]

def cambiar_modo_suenyo(modo, frame_consulta, frame_nuevo, label_horas_consulta=None, label_calidad_consulta=None):
    """
    Función: Alterna entre modo 'consulta' y 'nuevo' en la pestaña de sueño.
    Parámetros:
        . modo: variable StringVar que indica el modo actual
        . frame_consulta: frame Tkinter para mostrar datos existentes
        . frame_nuevo: frame Tkinter para introducir nuevos datos
        . label_horas_consulta: etiqueta opcional para mostrar horas en consulta
        . label_calidad_consulta: etiqueta opcional para mostrar calidad en consulta
    Return:
        Sin retorno, actualiza el frame
    """
    if modo.get() == "consulta":
        frame_consulta.pack(pady=10)
        frame_nuevo.pack_forget()
        if label_horas_consulta and label_calidad_consulta:
            label_horas_consulta.pack(pady=5)
            label_calidad_consulta.pack(pady=5)
    else:
        frame_consulta.pack_forget()
        frame_nuevo.pack(pady=10)
        if label_horas_consulta and label_calidad_consulta:
            label_horas_consulta.pack_forget()
            label_calidad_consulta.pack_forget()


def mostrar_resumen_suenyo(combo_fechas, label_horas, label_calidad, usuario):
    """
    Función: Muestra el resumen de sueño para la fecha seleccionada.
    Parámetros:
        . combo_fechas: combobox con las fechas disponibles
        . label_horas: etiqueta para mostrar horas de sueño
        . label_calidad: etiqueta para mostrar calidad de sueño
        . usuario: objeto usuario con acceso a sus registros
    Return:
        Sin retorno, actualiza las etiquetas
    """
    fecha_sel = combo_fechas.get()
    registros = usuario.suenyo.buscar_por_dia(fecha_sel)
    print(registros)
    if registros:
        _, _, fecha, horas, _, calidad = registros[0]
        label_horas.config(text=f'Horas: {horas}')
        label_calidad.config(text=f'Calidad: {calidad}')
    else:
        label_horas.config(text="Horas: 0")
        label_calidad.config(text="Calidad: -")

def obtener_id_calidad(conn, calidad):
    """
    Función: Devuelve el identificador único de una calidad de sueño.
    Parámetros:
        . conn: conexión a la BBDD
        . calidad: nombre de la calidad (str)
    Return:
        ID de la calidad (int) si existe, None en caso contrario
    """
    cursor = conn.cursor()
    cursor.execute("SELECT id_calidad FROM calidad WHERE calidad=?", (calidad,))
    resultado = cursor.fetchone()
    return resultado[0] if resultado else None


def guardar_nuevo_suenyo(entry_fecha, entry_horas, combo_calidad, usuario, conn, combo_fechas, label_horas, label_calidad):
    """
    Función: Guarda o actualiza un registro de sueño en la base de datos.
    Parámetros:
        . entry_fecha: campo de entrada de fecha
        . entry_horas: campo de entrada de horas de sueño
        . combo_calidad: combobox con calidades de sueño
        . usuario: objeto usuario
        . conn: conexión a la BBDD
        . combo_fechas: combobox de fechas para refrescar
        . label_horas: etiqueta para horas en consulta
        . label_calidad: etiqueta para calidad en consulta
    Return:
        Sin retorno, guarda en BD
    """
    fecha = entry_fecha.get().strip()
    horas = entry_horas.get().strip()
    calidad = combo_calidad.get().strip()

    if not fecha or not horas or not calidad:
        messagebox.showwarning('Aviso', 'Todos los campos son obligatorios.')
        return

    try:
        horas = float(horas)
    except ValueError:
        messagebox.showwarning('Aviso', 'Horas debe ser numérico.')
        return
    
    id_cali = obtener_id_calidad(conn, calidad)
    
    registros = usuario.suenyo.buscar_por_dia(fecha)
    if registros:
        actualizar = messagebox.askyesno('Confirmar', f'Ya existe registro para {fecha}. ¿Quieres actualizarlo?')
        if actualizar:
            usuario.suenyo.modifica_por_dia(fecha, horas, id_cali)
            messagebox.showinfo('Actualizado', f'Registro de sueño actualizado para {fecha}.')
        else:
            return
    else:
        usuario.suenyo.insertar(fecha, horas, id_cali)
        messagebox.showinfo('Guardado', f'Entrada de sueño guardada para {fecha}.')

    nuevas_fechas = gs.obtener_fechas_usuario(conn, 'suenyo', 'id_user_suenyo', usuario.id_user)
    combo_fechas['values'] = nuevas_fechas
    combo_fechas.current(len(nuevas_fechas)-1)
    mostrar_resumen_suenyo(combo_fechas, label_horas, label_calidad, usuario)

def validar_y_actualizar_horas(entry_horas, label_horas, btn_guardar):
    """
    Función: Valida que las horas sean numéricas.
    Parámetros:
        . entry_horas: campo de entrada de horas
        . label_horas: etiqueta para mostrar mensajes de validación
        . btn_guardar: botón de guardar que se habilita/deshabilita
    Return:
        Sin retorno, actualiza etiqueta y estado del botón
    """
    horas = entry_horas.get().strip()
    if not horas:
        label_horas.config(text='Horas incorrectas, debe ser numérico', fg='red')
        btn_guardar.config(state='disabled')
        return
    try:
        horas = float(horas)
        label_horas.config(text='', fg='black')  # limpia el mensaje
        btn_guardar.config(state='normal')
    except ValueError:
        label_horas.config(text='Horas incorrectas, debe ser numérico', fg='red')
        btn_guardar.config(state='disabled')

def limpia_nuevo(entry_fecha, entry_horas, combo_calidad, label_horas, label_calidad, btn_guardar_nuevo):
    """
    Función: Reinicia los valores de los campos al modo inicial.
    Parámetros:
        . entry_fecha: campo de fecha
        . entry_horas: campo de horas
        . combo_calidad: combobox de calidades
        . label_horas: etiqueta para horas
        . label_calidad: etiqueta para calidad
        . btn_guardar_nuevo: botón de guardar
    Return:
        Sin retorno, reinicia valores
    """
    entry_fecha.delete(0, tk.END)
    entry_fecha.insert(0, datetime.now().strftime('%Y-%m-%d'))
    entry_horas.delete(0, tk.END)
    entry_horas.insert(0, '0')
    combo_calidad.set('')
    label_horas.config(text="Horas: 0")
    label_calidad.config(text="Calidad: -")
    btn_guardar_nuevo.config(state='normal')


def obtener_suenyo_ultimos_dias(conn, id_user, max_dias=7):
    """
    Función: Obtiene los últimos registros de sueño de un usuario.
    Parámetros:
        . conn: conexión a la BBDD
        . id_user: identificador del usuario
        . max_dias: número máximo de días a recuperar (por defecto 7)
    Return:
        Lista de tuplas (fecha, horas) en orden cronológico
    """
    cursor = conn.cursor()
    cursor.execute("""
        SELECT fecha, horas
        FROM suenyo
        WHERE id_user_suenyo = ?
        ORDER BY fecha DESC
        LIMIT ?
    """, (id_user, max_dias))
    registros = cursor.fetchall()
    return registros[::-1]

def obtener_arrays_suenyo(conn):
    """
    Función: Obtiene todas las horas de sueño de usuarios activos.
    Parámetros:
        . conn: conexión a la BBDD
    Return:
        Diccionario {usuario: np.array(horas)}
    """
    cursor = conn.cursor()
    cursor.execute("""
        SELECT u.usuario, s.horas
          FROM suenyo s, usuario u
         WHERE s.id_user_suenyo = u.id_user
           AND u.activo = 1
      ORDER BY u.usuario, s.fecha
    """)
    registros = cursor.fetchall()

    datos = {}
    for usuario, horas in registros:
        if usuario not in datos:
            datos[usuario] = []
        datos[usuario].append(horas)

    for usuario in datos:
        datos[usuario] = np.array(datos[usuario])
    return datos

def mostrar_grafico_medias_suenyo(frame, conn):
    """
    Función: Genera gráfico con medias de horas de sueño por usuario activo.
    Parámetros:
        . frame: frame donde se coloca el gráfico
        . conn: conexión a la BBDD
    Return:
        Sin retorno, pinta gráfico
    """
    datos = obtener_arrays_suenyo(conn)
    medias = {u: np.mean(valores) if len(valores) > 0 else 0 for u, valores in datos.items()}

    usuarios = list(medias.keys())
    horas_medias = list(medias.values())

    fig, ax = plt.subplots(figsize=(6,4))
    ax.bar(usuarios, horas_medias, color='purple')
    ax.set_title('Media de horas de sueño (usuarios activos)')
    ax.set_ylabel('Horas')
    ax.tick_params(axis='x', rotation=30)

    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack(side='top', fill='both', expand=True)

