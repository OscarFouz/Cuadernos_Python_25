import tkinter as tk
from tkinter import ttk,messagebox
from datetime import datetime
import acceso as ac
import gestion as gs
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

# Cambiar modo en pestaña pasos
def cambiar_modo_pasos(modo, frame_consulta, frame_nuevo):
    """
    Función: Alterna entre modo 'consulta' y 'nuevo' en la pestaña de pasos.
    Parámetros:
        . modo: variable StringVar que indica el modo actual
        . frame_consulta: frame Tkinter para mostrar datos existentes
        . frame_nuevo: frame Tkinter para introducir nuevos datos
    Return:
        Sin retorno, actualiza el frame gráfica
    """
    if modo.get() == "consulta":
        frame_consulta.pack(pady=10)
        frame_nuevo.pack_forget()
    else:
        frame_consulta.pack_forget()
        frame_nuevo.pack(pady=10)


# Mostrar pasos y distancia
def mostrar_resumen_pasos(combo_fechas, label_pasos, label_distancia, usuario):
    """
    Función: Muestra el resumen de pasos y distancia para la fecha seleccionada.
    Parámetros:
        . combo_fechas: combobox con las fechas disponibles
        . label_pasos: etiqueta para mostrar número de pasos
        . label_distancia: etiqueta para mostrar distancia recorrida
        . usuario: objeto usuario con acceso a sus registros
    Return:
        Sin retorno, actualiza las etiquetas en la interfaz
    """
    fecha_sel = combo_fechas.get()
    registros = usuario.paso.buscar_por_dia(fecha_sel)
    print(registros)
    if registros:
        _, _, fecha, pasos, distancia = registros[0]
        # _, _, fecha, pasos, distancia = registros
        label_pasos.config(text=f'Pasos: {pasos}')
        label_distancia.config(text=f'Distancia: {distancia} Km (Paso = 0,8 m)')
    else:
        label_pasos.config(text="Pasos: 0")
        label_distancia.config(text='Distancia: 0 Km ')


# Guardar nueva entrada de pasos 
def guardar_nuevo_pasos(entry_fecha, entry_pasos, label_distancia, usuario, conn, combo_fechas, label_pasos):
    """
    Función: Guarda o actualiza un registro de pasos en la base de datos.
    Parámetros:
        . entry_fecha: campo de entrada de fecha
        . entry_pasos: campo de entrada de pasos
        . label_distancia: etiqueta que muestra la distancia calculada
        . usuario: objeto usuario
        . conn: conexión a la BBDD
        . combo_fechas: combobox de fechas para refrescar
        . label_pasos: etiqueta para mostrar pasos en consulta
    Return:
        Sin retorno, guarda en BD y actualiza interfaz
    """
    fecha = entry_fecha.get().strip()
    pasos = entry_pasos.get().strip()
    distancia = label_distancia.cget('text')

    distancia = distancia.replace('Distancia:', '').replace('Km', '').strip().replace('(Paso = 0,8 m)', '').strip()

    # convertir a float
    try:
        distancia = float(distancia)
    except ValueError:
        distancia = 0.0

    if not fecha or not pasos :
        messagebox.showwarning('Aviso', 'Todos los campos son obligatorios.')
        return

    try:
        pasos = int(pasos)
        distancia = float(distancia)
    except ValueError:
        messagebox.showwarning('Aviso', 'Pasos debe ser entero.')
        return

    # comprobar si ya existe registro
    registros = usuario.paso.buscar_por_dia(fecha)
    if registros:
        actualizar = messagebox.askyesno('Confirmar', f'Ya existe registro para {fecha}. ¿Quieres actualizarlo?')
        if actualizar:
            usuario.paso.modifica_por_dia(fecha, pasos, distancia)
            messagebox.showinfo('Actualizado', f'Registro de pasos actualizado para {fecha}.')
        else:
            return
    else:
        usuario.paso.insertar(fecha, pasos, distancia)
        messagebox.showinfo('Guardado', f'Entrada de pasos guardada para {fecha}.')

    # refrescar combo fechas
    nuevas_fechas = gs.obtener_fechas_usuario(conn, 'paso', 'id_user_paso', usuario.id_user)
    combo_fechas['values'] = nuevas_fechas
    combo_fechas.current(len(nuevas_fechas)-1)
    mostrar_resumen_pasos(combo_fechas, label_pasos, label_distancia, usuario)

# Actualizar distancia
def validar_y_actualizar_distancia(entry_pasos, label_distancia, btn_guardar):
    """
    Función: Valida que los pasos sean un número entero y actualiza la distancia.
    Parámetros:
        . entry_pasos: campo de entrada de pasos
        . label_distancia: etiqueta para mostrar distancia calculada
        . btn_guardar: botón de guardar que se habilita/deshabilita
    Return:
        Sin retorno, actualiza etiqueta y estado del botón
    """
    pasos = entry_pasos.get().strip()

    # vacío inválido hasta que haya número
    if not pasos:
        label_distancia.config(text='pasos incorrectos debe ser un numero', fg='red')
        btn_guardar.config(state='disabled')
        return

    # dígitos: válido
    if pasos.isdigit():
        pasos = int(pasos)
        distancia = round((pasos * 0.8) / 1000, 2)
        label_distancia.config(text=f'Distancia: {distancia} Km (Paso = 0,8 m)', fg='black')
        btn_guardar.config(state='normal')
    else:
        # cualquier carácter no numérico
        label_distancia.config(text='pasos incorrectos debe ser un numero', fg='red')
        btn_guardar.config(state='disabled')

def limpia_nuevo(entry_fecha, entry_pasos, label_distancia, btn_guardar_nuevo):
    """
    Función: Reinicia los valores de los campos al modo inicial.
    Parámetros:
        . entry_fecha: campo de fecha
        . entry_pasos: campo de pasos
        . label_distancia: etiqueta para distancia
        . btn_guardar_nuevo: botón de guardar
    Return:
        Sin retorno, reinicia valores en la interfaz
    """
    entry_fecha.delete(0, tk.END)
    entry_fecha.insert(0, datetime.now().strftime('%Y-%m-%d'))
    entry_pasos.delete(0, tk.END)
    entry_pasos.insert(0, '0')
    label_distancia.config(text="Distancia: 0 Km")
    btn_guardar_nuevo.config(state='normal')


def obtener_pasos_ultimos_dias(conn, id_user, max_dias=7):
    """
    Función: Obtiene los últimos registros de pasos de un usuario.
    Parámetros:
        . conn: conexión a la BBDD
        . id_user: identificador del usuario
        . max_dias: número máximo de días a recuperar (por defecto 7)
    Return:
        Lista de tuplas (fecha, pasos) en orden cronológico
    """
    cursor = conn.cursor()
    cursor.execute("""
        SELECT fecha, pasos
        FROM paso
        WHERE id_user_paso = ?
        ORDER BY fecha DESC
        LIMIT ?
    """, (id_user, max_dias))
    registros = cursor.fetchall()
    # invertir para que queden en orden cronológico
    return registros[::-1]

import sqlite3
from datetime import datetime, timedelta

def obtener_pasos_ultimos_7(conn, id_user):
    """
    Función: Obtiene los pasos de los últimos 7 días de un usuario.
    Parámetros:
        . conn: conexión a la BBDD
        . id_user: identificador del usuario
    Return:
        Lista de valores de pasos (int) de los últimos 7 días
    """
    cursor = conn.cursor()
    cursor.execute("""
        SELECT fecha, pasos
        FROM paso
        WHERE id_user_paso = ?
        ORDER BY fecha DESC
        LIMIT 7
    """, (id_user,))
    registros = cursor.fetchall()
    # devolvemos solo los valores de pasos
    return [r[1] for r in registros]


def obtener_arrays_pasos_distancia(conn):
    """
    Función: Obtiene arrays de pasos y distancia para usuarios activos.
    Parámetros:
        . conn: conexión a la BBDD
    Return:
        Diccionario {usuario: {'pasos': np.array, 'distancia': np.array}}
    """
    cursor = conn.cursor()
    cursor.execute("""
        SELECT u.usuario, p.pasos, p.distancia
          FROM paso p, usuario u
         WHERE p.id_user_paso = u.id_user
           AND u.activo = 1
      ORDER BY u.usuario, p.fecha
    """)
    registros = cursor.fetchall()

    datos = {}
    for usuario, pasos, distancia in registros:
        if usuario not in datos:
            datos[usuario] = {'pasos': [], 'distancia': []}
        datos[usuario]['pasos'].append(pasos)
        datos[usuario]['distancia'].append(distancia)

    # Convertir listas a arrays numpy
    for usuario in datos:
        datos[usuario]['pasos'] = np.array(datos[usuario]['pasos'])
        datos[usuario]['distancia'] = np.array(datos[usuario]['distancia'])

    return datos

def calcular_medias_pasos(datos):
    """
    Función: Calcula las medias de pasos y distancia por usuario.
    Parámetros:
        . datos: diccionario {usuario: {'pasos': array, 'distancia': array}}
    Return:
        Diccionario {usuario: {'media_pasos': float, 'media_distancia': float}}
    """
    medias = {}
    for usuario, valores in datos.items():
        medias[usuario] = {
            'media_pasos': np.mean(valores['pasos']) if len(valores['pasos']) > 0 else 0,
            'media_distancia': np.mean(valores['distancia']) if len(valores['distancia']) > 0 else 0
        }
    return medias

def mostrar_grafico_medias_pasos(frame, conn):
    """
    Función: Genera gráfico con medias de pasos y distancia de usuarios activos.
    Parámetros:
        . frame: frame donde se coloca el gráfico
        . conn: conexión a la BBDD
    Return:
        Sin retorno, pinta gráfico en la interfaz
    """
    datos = obtener_arrays_pasos_distancia(conn)
    medias = calcular_medias_pasos(datos)

    usuarios = list(medias.keys())
    pasos_medias = [medias[u]['media_pasos'] for u in usuarios]
    dist_medias = [medias[u]['media_distancia'] for u in usuarios]

    fig, ax = plt.subplots(1, 2, figsize=(10,4))

    # gráfico de pasos
    ax[0].bar(usuarios, pasos_medias, color='skyblue')
    ax[0].set_title('Media de pasos (usuarios activos)')
    ax[0].set_ylabel('Pasos')
    ax[0].tick_params(axis='x', rotation=30)

    # gráfico de distancia
    ax[1].bar(usuarios, dist_medias, color='lightgreen')
    ax[1].set_title('Media de distancia (usuarios activos)')
    ax[1].set_ylabel('Km')
    ax[1].tick_params(axis='x', rotation=30)

    # Aquí añades el canvas y lo insertas en el frame
    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack(side='top', fill='both', expand=True)