
# imports
import carga_inicial as ci
import tkinter as tk
from tkinter import ttk,messagebox
from datetime import datetime
import acceso as ac
import pasos as ps
import agua as ag
import suenyo as sy
import ejercicio as ej
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Generación de tablas y carga inicial
def carga_inicial(conn):   
    """
    Función: Inicializa la base de datos creando las tablas necesarias e insertando valores iniciales.
    Parámetros:
        . conn: conexión a la BBDD
    Return:
        Sin retorno, crea tablas e inserta datos si no existen.
    Detalles:
        - Comprueba si la tabla 'usuario' existe.
        - Si no existe, crea todas las tablas (usuario, acceso, agua, actividad, intensidad, ejercicio, calidad, sueño, paso).
        - Inserta valores iniciales en las tablas de referencia (actividad, calidad, intensidad, acceso, usuario).
        - Inserta datos de ejemplo en tablas de pasos, agua, sueño y ejercicio.
        - Si la base ya está inicializada, muestra un mensaje en consola.
    """
    # Control de si se ha realizado ya la carga inicial
    if not ci.existe_tabla('usuario', conn):
        ci.crear_tabla_usuario(conn)
        ci.crear_tabla_acceso(conn) 
        ci.crear_tabla_agua(conn)
        ci.crear_tabla_actividad(conn)
        ci.crear_tabla_intensidad(conn)        
        ci.crear_tabla_ejercicio(conn)
        ci.crear_tabla_calidad(conn)        
        ci.crear_tabla_suenyo(conn)
        ci.crear_tabla_paso(conn)

        # insertar valores iniciales
        ci.insertar_valores_actividad(conn)
        ci.insertar_valores_calidad(conn)
        ci.insertar_valores_intensidad(conn)
        ci.insertar_valores_acceso(conn)
        ci.insertar_valores_usuario(conn)

        # insertar datos de ejemplo
        ci.insertar_pasos(conn)
        ci.insertar_agua(conn)
        ci.insertar_suenyo(conn)
        ci.insertar_ejercicio(conn)
    else:
        print('La base de datos ya ha sido inicializada.')

def validar_fecha(entry_fecha):
    """
    Función: Valida que la fecha introducida tenga el formato correcto (YYYY-MM-DD).
    Parámetros:
        . entry_fecha: widget Entry de Tkinter que contiene la fecha introducida por el usuario
    Return:
        True si la fecha es válida, False si no lo es.
    Detalles:
        - Intenta convertir la cadena a un objeto datetime con formato '%Y-%m-%d'.
        - Si falla, muestra un mensaje de advertencia y retorna False.
    """
    fecha = entry_fecha.get().strip()
    try:
        datetime.strptime(fecha, '%Y-%m-%d')
        return True
    except ValueError:
        messagebox.showwarning('Aviso', 'Fecha inválida. Debe tener formato YYYY-MM-DD.')
        return False


def obtener_fechas_usuario(conn, tabla, campo_usuario, id_user):
    """
    Función: Devuelve todas las fechas únicas de una tabla para un usuario,
             ordenadas de más reciente a más antigua.
    Parámetros:
        . conn          -> conexión SQLite
        . tabla         -> nombre de la tabla (ej: 'paso', 'agua', 'suenyo')
        . campo_usuario -> nombre del campo que referencia al usuario (ej: 'id_user_paso')
        . id_user       -> identificador del usuario (int)
    Retorna:
        Lista de fechas en formato texto (str), ordenadas de más reciente a más antigua
    """
    cursor = conn.cursor()
    query = f"SELECT DISTINCT fecha FROM {tabla} WHERE {campo_usuario}=? ORDER BY fecha DESC"
    cursor.execute(query, (id_user,))
    return [row[0] for row in cursor.fetchall()]


def validar_entry_numerico(entry, label, btn_guardar, 
                           tipo='int', 
                           mensaje_error='Valor incorrecto, debe ser numérico',
                           formato_ok=None):
    """
    Función: Valida que el valor introducido en un Entry sea numéricos.
    Parámetros:
        . entry         -> widget Entry de Tkinter con el valor a validar
        . label         -> etiqueta Tkinter para mostrar mensajes de validación
        . btn_guardar   -> botón Tkinter que se habilita/deshabilita según validez
        . tipo          -> 'int' para enteros, 'float' para decimales
        . mensaje_error -> texto mostrado si el valor no es válido
        . formato_ok    -> función opcional que recibe el valor válido y devuelve el texto a mostrar en la etiqueta
    Retorna:
        True si el valor es válido, False en caso contrario
    """
    valor = entry.get().strip()
    if not valor:
        label.config(text=mensaje_error, fg='red')
        btn_guardar.config(state='disabled')
        return False

    try:
        if tipo == 'int':
            num = int(valor)
        else:
            num = float(valor)

        # si hay formato personalizado, úsalo
        if formato_ok:
            label.config(text=formato_ok(num), fg='black')
        else:
            label.config(text='', fg='black')

        btn_guardar.config(state='normal')
        return True
    except ValueError:
        label.config(text=mensaje_error, fg='red')
        btn_guardar.config(state='disabled')
        return False

# Pantalla principal
# Función para construir la pestaña Usuario 
def tab_usuario(frame, usuario, conn):
    """
    Función: Construye la pestaña de Usuario (solo accesible para administradores).
    Parámetros:
        . frame   -> frame Tkinter donde se dibuja la pestaña
        . usuario -> objeto Usuario con acceso y permisos
        . conn    -> conexión a la BBDD
    Retorna:
        Sin retorno, genera widgets y lógica de gestión de usuarios
    """
    usuarios = ac.obtener_usuarios(conn)
    dic_usuarios = {row[1]: row[0] for row in usuarios}
    
    nombres = list(dic_usuarios.keys())
    # print(dic_usuarios)
    modo = tk.StringVar(value='modificar')

    # --- Contenedor horizontal para los radio buttons ---
    frame_radios = tk.Frame(frame)
    frame_radios.pack(pady=5)

    tk.Radiobutton(frame_radios, text='Modificar usuario existente', variable=modo, value='modificar',
                   command=lambda: ac.cambiar_modo(modo, combo_usuarios, entry_usuario, entry_password, combo_acceso, combo_activo, usuario, conn)).pack(side='left', padx=10)
    tk.Radiobutton(frame_radios, text='Crear usuario nuevo', variable=modo, value='nuevo',
                   command=lambda: ac.cambiar_modo(modo, combo_usuarios, entry_usuario, entry_password, combo_acceso, combo_activo, usuario, conn)).pack(side='left', padx=10)

    # Combo de usuarios
    tk.Label(frame, text='Selecciona usuario:').pack(pady=5)
    combo_usuarios = ttk.Combobox(frame, values=nombres, state='readonly')
    combo_usuarios.pack(pady=5)

    # Entradas comunes
    tk.Label(frame, text='Usuario:').pack(pady=5)
    entry_usuario = tk.Entry(frame)
    entry_usuario.pack(pady=5)

    tk.Label(frame, text='Password:').pack(pady=5)
    entry_password = tk.Entry(frame)
    entry_password.pack(pady=5)

    tk.Label(frame, text='Acceso:').pack(pady=5)
    combo_acceso = ttk.Combobox(frame, values=['0 - sin acceso', '1 - acceso usuarios'], state='readonly')
    combo_acceso.pack(pady=5)

    tk.Label(frame, text='Activo:').pack(pady=5)
    combo_activo = ttk.Combobox(frame, values=['0 - No activo', '1 - Activo'], state='readonly')
    combo_activo.pack(pady=5)

    # Evento al seleccionar usuario
    def on_select(event=None):
        if modo.get() == 'modificar':
            nombre_sel = combo_usuarios.get()
            id_sel = dic_usuarios[nombre_sel]
            ac.cargar_datos_usuario(id_sel, entry_usuario, entry_password, combo_acceso, combo_activo, usuario, conn)

    combo_usuarios.bind('<<ComboboxSelected>>', on_select)

    # Botón guardar
    tk.Button(frame, text='Guardar',
              command=lambda: ac.guardar_general(modo, usuario, entry_usuario, entry_password, combo_acceso, combo_activo, combo_usuarios, conn)).pack(pady=10)

    # Inicializar con primer usuario
    if nombres:
        combo_usuarios.current(0)
        on_select()

def tab_agua(frame, usuario, conn):
    """
    Función: Construye la pestaña de Agua dentro de la aplicación.
    Parámetros:
        . frame   -> frame Tkinter donde se dibuja la pestaña
        . usuario -> objeto Usuario con acceso a sus registros
        . conn    -> conexión a la BBDD
    Retorna:
        Sin retorno, genera widgets y lógica de consulta/entrada de agua
    """
    datos = usuario.datos_usuario()
    nombre_usuario = datos[1] if datos else usuario.id_user

    tk.Label(frame, text=f'Litros de agua consumidos por {nombre_usuario}').pack(pady=10)

    fechas = obtener_fechas_usuario(conn, 'agua', 'id_user_agua', usuario.id_user)
    if not fechas:
        fechas = [datetime.now().strftime('%Y-%m-%d')]

    modo = tk.StringVar(value='consulta')
    frame_radios = tk.Frame(frame)
    frame_radios.pack(pady=5)

    frame_consulta = tk.Frame(frame)
    frame_consulta.pack(pady=10)

    frame_nuevo = tk.Frame(frame)
    frame_nuevo.pack_forget()

    tk.Radiobutton(frame_radios, text='Consulta por día', variable=modo, value='consulta',
                   command=lambda: ag.cambiar_modo_agua(modo, frame_consulta, frame_nuevo)).pack(side='left', padx=10)
    tk.Radiobutton(frame_radios, text='Nueva entrada', variable=modo, value='nuevo',
                   command=lambda: (
                       ag.cambiar_modo_agua(modo, frame_consulta, frame_nuevo),
                       ag.limpia_nuevo(entry_fecha, entry_litros, label_litros_nuevo, btn_guardar_nuevo)
                   )).pack(side='left', padx=10)

    # consulta
    tk.Label(frame_consulta, text='Día:').pack(pady=5)
    combo_fechas = ttk.Combobox(frame_consulta, values=fechas, state='readonly')
    combo_fechas.current(0)
    combo_fechas.pack(pady=5)

    label_litros_consulta = tk.Label(frame_consulta, text='')
    label_litros_consulta.pack(pady=5)

    combo_fechas.bind('<<ComboboxSelected>>',
                      lambda event: ag.mostrar_resumen_agua(combo_fechas, label_litros_consulta, usuario))
    ag.mostrar_resumen_agua(combo_fechas, label_litros_consulta, usuario)

    # gráfico últimos 7 días
    registros = ag.obtener_agua_ultimos_dias(conn, usuario.id_user, 7)
    if registros:
        fechas_graf = [r[0] for r in registros]
        litros_graf = [r[1] for r in registros]

        fig, ax = plt.subplots(figsize=(5,3))
        ax.bar(fechas_graf, litros_graf, color='skyblue')
        ax.set_title('Agua últimos 7 días')
        ax.set_ylabel('Litros')
        plt.xticks(rotation=45)

        canvas = FigureCanvasTkAgg(fig, master=frame_consulta)
        canvas.draw()
        canvas.get_tk_widget().pack(pady=10)

    # gráfico medias
    ag.mostrar_grafico_medias_agua(frame_consulta, conn)


    # nuevo
    tk.Label(frame_nuevo, text='Fecha (YYYY-MM-DD):').pack(pady=5)
    entry_fecha = tk.Entry(frame_nuevo)
    entry_fecha.insert(0, datetime.now().strftime('%Y-%m-%d'))
    entry_fecha.pack(pady=5)

    tk.Label(frame_nuevo, text='Litros:').pack(pady=5)
    entry_litros = tk.Entry(frame_nuevo)
    entry_litros.insert(0, '0')
    entry_litros.pack(pady=5)

    label_litros_nuevo = tk.Label(frame_nuevo, text='Litros: 0')
    label_litros_nuevo.pack(pady=5)

    btn_guardar_nuevo = tk.Button(
        frame_nuevo,
        text='Guardar entrada',
        state='normal',
        command=lambda: (
            validar_fecha(entry_fecha) and
            ag.guardar_nuevo_agua(entry_fecha, entry_litros, usuario, conn, combo_fechas, label_litros_consulta)
        )
    )
    btn_guardar_nuevo.pack(pady=10)

    # entry_litros.bind('<KeyRelease>',lambda event: ag.validar_y_actualizar_litros(entry_litros, label_litros_nuevo, btn_guardar_nuevo))
    entry_litros.bind('<KeyRelease>', 
    lambda event: validar_entry_numerico(
        entry_litros, 
        label_litros_nuevo, 
        btn_guardar_nuevo, 
        tipo='float',
        mensaje_error='Litros incorrectos, debe ser numérico',
        formato_ok=lambda l: f'Litros: {l}'
        )
    )

    entry_fecha.bind('<FocusOut>', lambda event: validar_fecha(entry_fecha))

def tab_suenyo(frame, usuario, conn):
    """
    Función: Construye la pestaña de Sueño dentro de la aplicación.
    Parámetros:
        . frame   -> frame Tkinter donde se dibuja la pestaña
        . usuario -> objeto Usuario con acceso a sus registros
        . conn    -> conexión a la BBDD
    Retorna:
        Sin retorno, genera widgets y lógica de consulta/entrada de sueño
    """
    datos = usuario.datos_usuario()
    nombre_usuario = datos[1] if datos else usuario.id_user

    tk.Label(frame, text=f'Sueño de usuario {nombre_usuario}').pack(pady=10)

    fechas = obtener_fechas_usuario(conn, 'suenyo', 'id_user_suenyo', usuario.id_user)
    if not fechas:
        fechas = [datetime.now().strftime('%Y-%m-%d')]

    modo = tk.StringVar(value='consulta')
    frame_radios = tk.Frame(frame)
    frame_radios.pack(pady=5)

    frame_consulta = tk.Frame(frame)
    frame_consulta.pack(pady=10)

    frame_nuevo = tk.Frame(frame)
    frame_nuevo.pack_forget()

    tk.Radiobutton(frame_radios, text='Consulta por día', variable=modo, value='consulta',
                command=lambda: sy.cambiar_modo_suenyo(modo, frame_consulta, frame_nuevo,
                                                        label_horas_consulta, label_calidad_consulta)).pack(side='left', padx=10)

    tk.Radiobutton(frame_radios, text='Nueva entrada', variable=modo, value='nuevo',
                command=lambda: (
                    sy.cambiar_modo_suenyo(modo, frame_consulta, frame_nuevo,
                                            label_horas_consulta, label_calidad_consulta),
                   sy.limpia_nuevo(entry_fecha, entry_horas, combo_calidad,
                                   label_horas_nuevo, label_calidad_nuevo, btn_guardar_nuevo)
               )).pack(side='left', padx=10)

    # consulta
    tk.Label(frame_consulta, text='Día:').pack(pady=5)
    combo_fechas = ttk.Combobox(frame_consulta, values=fechas, state='readonly')
    combo_fechas.current(0)
    combo_fechas.pack(pady=5)

    label_horas_consulta = tk.Label(frame_consulta, text='')
    label_horas_consulta.pack(pady=5)

    label_calidad_consulta = tk.Label(frame_consulta, text='')
    label_calidad_consulta.pack(pady=5)

    combo_fechas.bind('<<ComboboxSelected>>',
                      lambda event: sy.mostrar_resumen_suenyo(combo_fechas,
                                                             label_horas_consulta,
                                                             label_calidad_consulta,
                                                             usuario))
    sy.mostrar_resumen_suenyo(combo_fechas, label_horas_consulta, label_calidad_consulta, usuario)


    # gráfico últimos 7 días
    registros = sy.obtener_suenyo_ultimos_dias(conn, usuario.id_user, 7)
    if registros:
        fechas_graf = [r[0] for r in registros]
        horas_graf = [r[1] for r in registros]

        fig, ax = plt.subplots(figsize=(5,3))
        ax.bar(fechas_graf, horas_graf, color='orange')
        ax.set_title('Sueño últimos 7 días')
        ax.set_ylabel('Horas')
        plt.xticks(rotation=45)

        canvas = FigureCanvasTkAgg(fig, master=frame_consulta)
        canvas.draw()
        canvas.get_tk_widget().pack(pady=10)

    # gráfico medias
    sy.mostrar_grafico_medias_suenyo(frame_consulta, conn)


    # nuevo
    tk.Label(frame_nuevo, text='Fecha (YYYY-MM-DD):').pack(pady=5)
    entry_fecha = tk.Entry(frame_nuevo)
    entry_fecha.insert(0, datetime.now().strftime('%Y-%m-%d'))
    entry_fecha.pack(pady=5)

    tk.Label(frame_nuevo, text='Horas:').pack(pady=5)
    entry_horas = tk.Entry(frame_nuevo)
    entry_horas.insert(0, '0')
    entry_horas.pack(pady=5)

    # Label para mensajes de validación (inicialmente vacío)
    label_horas_nuevo = tk.Label(frame_nuevo, text='', fg='red')
    label_horas_nuevo.pack(pady=5)

    tk.Label(frame_nuevo, text='Calidad:').pack(pady=5)
    calidades = sy.obtener_calidad_suenyo(conn)
    combo_calidad = ttk.Combobox(frame_nuevo, values=calidades, state='readonly')
    combo_calidad.pack(pady=5)
    
    # if 'Buena' in calidades:
    #     combo_calidad.set('Buena')
    combo_calidad.current(0)

    # label_horas_nuevo = tk.Label(frame_nuevo, text='Horas: 0')
    # label_horas_nuevo.pack(pady=5)

    # label_calidad_nuevo = tk.Label(frame_nuevo, text='Calidad: -')
    # label_calidad_nuevo.pack(pady=5)

    btn_guardar_nuevo = tk.Button(
        frame_nuevo,
        text='Guardar entrada',
        state='normal',
        command=lambda: (
            validar_fecha(entry_fecha) and
            sy.guardar_nuevo_suenyo(entry_fecha, entry_horas, combo_calidad,
                                    usuario, conn, combo_fechas,
                                    label_horas_consulta, label_calidad_consulta)
        )
    )
    btn_guardar_nuevo.pack(pady=10)

    # entry_horas.bind('<KeyRelease>',lambda event: sy.validar_y_actualizar_horas(entry_horas, label_horas_nuevo, btn_guardar_nuevo))
    entry_horas.bind('<KeyRelease>', 
        lambda event: validar_entry_numerico(
            entry_horas, 
            label_horas_nuevo, 
            btn_guardar_nuevo, 
            tipo='float',
            mensaje_error='Horas incorrectas, debe ser numérico',
            formato_ok=lambda h: f'Horas: {h}'
            )
        )

    entry_fecha.bind('<FocusOut>', lambda event: validar_fecha(entry_fecha))


def tab_pasos(frame, usuario, conn):
    """
    Función: Construye la pestaña de Pasos dentro de la aplicación.
    Parámetros:
        . frame   -> frame Tkinter donde se dibuja la pestaña
        . usuario -> objeto Usuario con acceso a sus registros
        . conn    -> conexión a la BBDD
    Retorna:
        Sin retorno, genera widgets y lógica de consulta/entrada de pasos
    """
    datos = usuario.datos_usuario()
    nombre_usuario = datos[1] if datos else usuario.id_user

    tk.Label(frame, text=f'Pasos diarios de usuario {nombre_usuario}').pack(pady=10)

    fechas = obtener_fechas_usuario(conn, 'paso', 'id_user_paso', usuario.id_user)
    if not fechas:
        fechas = [datetime.now().strftime('%Y-%m-%d')]

    modo = tk.StringVar(value='consulta')
    frame_radios = tk.Frame(frame)
    frame_radios.pack(pady=5)

    frame_consulta = tk.Frame(frame)
    frame_consulta.pack(pady=10)

    frame_nuevo = tk.Frame(frame)
    frame_nuevo.pack_forget()

    tk.Radiobutton(frame_radios, text='Consulta por día', variable=modo, value='consulta',
                   command=lambda: ps.cambiar_modo_pasos(modo, frame_consulta, frame_nuevo)).pack(side='left', padx=10)
    tk.Radiobutton(frame_radios, text='Nueva entrada', variable=modo, value='nuevo',
                   command=lambda: (
                       ps.cambiar_modo_pasos(modo, frame_consulta, frame_nuevo),
                       ps.resetear_nuevo(entry_fecha, entry_pasos, label_distancia_nuevo, btn_guardar_nuevo)
                   )).pack(side='left', padx=10)

    # consulta
    tk.Label(frame_consulta, text='Día:').pack(pady=5)
    combo_fechas = ttk.Combobox(frame_consulta, values=fechas, state='readonly')
    combo_fechas.current(0)
    combo_fechas.pack(pady=5)

    label_pasos_consulta = tk.Label(frame_consulta, text='')
    label_pasos_consulta.pack(pady=5)

    label_distancia_consulta = tk.Label(frame_consulta, text='')
    label_distancia_consulta.pack(pady=5)

    combo_fechas.bind('<<ComboboxSelected>>',
                      lambda event: ps.mostrar_resumen_pasos(combo_fechas,
                                                            label_pasos_consulta,
                                                            label_distancia_consulta,
                                                            usuario))
    ps.mostrar_resumen_pasos(combo_fechas, label_pasos_consulta, label_distancia_consulta, usuario)

    # gráfico de últimos 7 días
    registros = ps.obtener_pasos_ultimos_dias(conn, usuario.id_user, 7)
    if registros:
        fechas_graf = [r[0] for r in registros]
        pasos_graf = [r[1] for r in registros]

        fig, ax = plt.subplots(figsize=(5,3))
        ax.bar(fechas_graf, pasos_graf, color='skyblue')
        ax.set_title('Pasos últimos 7 días')
        ax.set_ylabel('Número de pasos')
        ax.set_xlabel('Fecha')
        plt.xticks(rotation=45)

        canvas = FigureCanvasTkAgg(fig, master=frame_consulta)
        canvas.draw()
        canvas.get_tk_widget().pack(pady=10)

    # gráfico de medias de usuarios activos
    ps.mostrar_grafico_medias_pasos(frame_consulta, conn)

   
    # nuevo
    tk.Label(frame_nuevo, text='Fecha (YYYY-MM-DD):').pack(pady=5)
    entry_fecha = tk.Entry(frame_nuevo)
    entry_fecha.insert(0, datetime.now().strftime('%Y-%m-%d'))
    entry_fecha.pack(pady=5)

    tk.Label(frame_nuevo, text='Pasos:').pack(pady=5)
    entry_pasos = tk.Entry(frame_nuevo)
    entry_pasos.insert(0, '0')
    entry_pasos.pack(pady=5)

    label_distancia_nuevo = tk.Label(frame_nuevo, text='Distancia: 0 Km')
    label_distancia_nuevo.pack(pady=5)

    btn_guardar_nuevo = tk.Button(
        frame_nuevo,
        text='Guardar entrada',
        state='normal',
        command=lambda: (
            validar_fecha(entry_fecha) and
            ps.guardar_nuevo_pasos(entry_fecha, entry_pasos, label_distancia_consulta,
                                   usuario, conn, combo_fechas, label_pasos_consulta)
        )
    )
    btn_guardar_nuevo.pack(pady=10)

    # entry_pasos.bind('<KeyRelease>', lambda event: ps.validar_y_actualizar_distancia(entry_pasos, label_distancia_nuevo, btn_guardar_nuevo))
    entry_pasos.bind('<KeyRelease>', 
        lambda event: validar_entry_numerico(
            entry_pasos, 
            label_distancia_nuevo, 
            btn_guardar_nuevo, 
            tipo='int',
            mensaje_error='Pasos incorrectos, debe ser un número entero',
            formato_ok=lambda p: f'Distancia: {round((p * 0.8) / 1000, 2)} Km (Paso = 0,8 m)'
            )
        )
    entry_fecha.bind('<FocusOut>', lambda event: validar_fecha(entry_fecha))


def tab_ejercicio(frame, usuario, conn):
    """
    Función: Construye la pestaña de Ejercicio dentro de la aplicación.
    Parámetros:
        . frame   -> frame Tkinter donde se dibuja la pestaña
        . usuario -> objeto Usuario con acceso a sus registros
        . conn    -> conexión a la BBDD
    Retorna:
        Sin retorno, genera widgets y lógica de consulta/entrada de ejercicio
    """
    datos = usuario.datos_usuario()
    nombre_usuario = datos[1] if datos else usuario.id_user

    tk.Label(frame, text=f'Ejercicio de usuario {nombre_usuario}').pack(pady=10)

    # Fechas de ejercicio
    fechas = obtener_fechas_usuario(conn, 'ejercicio', 'id_user_ejer', usuario.id_user)
    if not fechas:
        fechas = [datetime.now().strftime('%Y-%m-%d')]

    modo = tk.StringVar(value='consulta')
    frame_radios = tk.Frame(frame)
    frame_radios.pack(pady=5)

    frame_consulta = tk.Frame(frame)
    frame_consulta.pack(pady=10)

    frame_nuevo = tk.Frame(frame)
    frame_nuevo.pack_forget()

    tk.Radiobutton(frame_radios, text='Consulta por día', variable=modo, value='consulta',
                   command=lambda: ej.cambiar_modo_ejercicio(modo, frame_consulta, frame_nuevo,
                                                            label_intensidad_consulta)).pack(side='left', padx=10)

    tk.Radiobutton(frame_radios, text='Nueva entrada', variable=modo, value='nuevo',
                   command=lambda: (
                       ej.cambiar_modo_ejercicio(modo, frame_consulta, frame_nuevo,
                                                 label_intensidad_consulta),
                       ej.limpia_nuevo(entry_fecha, combo_actividad, entry_duracion, combo_intensidad,
                                      entry_duracion, combo_actividad, combo_intensidad, btn_guardar_nuevo)
                   )).pack(side='left', padx=10)

    # consulta
    tk.Label(frame_consulta, text='Día:').pack(pady=5)
    combo_fechas = ttk.Combobox(frame_consulta, values=fechas, state='readonly')
    combo_fechas.current(0)
    combo_fechas.pack(pady=5)

    label_intensidad_consulta = tk.Label(frame_consulta, text='')
    label_intensidad_consulta.pack(pady=5)

    label_duracion_consulta = tk.Label(frame_consulta, text='')
    label_duracion_consulta.pack(pady=5)

    label_actividad_consulta = tk.Label(frame_consulta, text='')
    label_actividad_consulta.pack(pady=5)

    label_intensidad_consulta = tk.Label(frame_consulta, text='')
    label_intensidad_consulta.pack(pady=5)

    combo_fechas.bind('<<ComboboxSelected>>',
        lambda event: ej.mostrar_resumen_ejercicio(combo_fechas,
                                                label_duracion_consulta,
                                                label_actividad_consulta,
                                                label_intensidad_consulta,
                                                usuario))

    ej.mostrar_resumen_ejercicio(combo_fechas,
                                label_duracion_consulta,
                                label_actividad_consulta,
                                label_intensidad_consulta,
                                usuario)

    # gráfico últimos 7 días
    registros = ej.obtener_ejercicio_ultimos_dias(conn, usuario.id_user, 7)
    if registros:
        fechas_graf = [r[0] for r in registros]
        duraciones_graf = [r[1] for r in registros]

        fig, ax = plt.subplots(figsize=(5,3))
        ax.bar(fechas_graf, duraciones_graf, color='skyblue')
        ax.set_title('Ejercicio últimos 7 días')
        ax.set_ylabel('Duración (min)')
        ax.set_xlabel('Fecha')
        plt.xticks(rotation=45)

        canvas = FigureCanvasTkAgg(fig, master=frame_consulta)
        canvas.draw()
        canvas.get_tk_widget().pack(pady=10)

    # gráfico medias de usuarios activos
    ej.mostrar_grafico_medias_ejercicio(frame_consulta, conn)

    # nuevo
    tk.Label(frame_nuevo, text='Fecha (YYYY-MM-DD):').pack(pady=5)
    entry_fecha = tk.Entry(frame_nuevo)
    entry_fecha.insert(0, datetime.now().strftime('%Y-%m-%d'))
    entry_fecha.pack(pady=5)

    tk.Label(frame_nuevo, text='Duración (min):').pack(pady=5)
    entry_duracion = tk.Entry(frame_nuevo)
    entry_duracion.insert(0, '0')
    entry_duracion.pack(pady=5)

    # Label para mensajes de validación (inicialmente vacío)
    label_duracion_nuevo = tk.Label(frame_nuevo, text='', fg='red')
    label_duracion_nuevo.pack(pady=5)

    tk.Label(frame_nuevo, text='Intensidad:').pack(pady=5)
    intensidades = ej.obtener_intensidades(conn)
    combo_intensidad = ttk.Combobox(frame_nuevo, values=intensidades, state='readonly')
    combo_intensidad.current(0)  # fuerza primera opción
    combo_intensidad.pack(pady=5)
    

    tk.Label(frame_nuevo, text='Actividad:').pack(pady=5)
    intensidades = ej.obtener_actividades(conn)
    combo_actividad = ttk.Combobox(frame_nuevo, values=intensidades, state='readonly')
    combo_actividad.current(0)  # fuerza primera opción
    combo_actividad.pack(pady=5)
    

    btn_guardar_nuevo = tk.Button(
        frame_nuevo,
        text='Guardar entrada',
        state='normal',
        command=lambda: (
            validar_fecha(entry_fecha) and
                ej.guardar_nuevo_ejercicio(entry_fecha, combo_actividad, entry_duracion, combo_intensidad,
                           usuario, conn, combo_fechas,
                           label_duracion_consulta, label_actividad_consulta, label_intensidad_consulta)

        )
    )
    btn_guardar_nuevo.pack(pady=10)

    # validación de duración en tiempo real
    # entry_duracion.bind('<KeyRelease>',lambda event: ej.validar_y_actualizar_duracion(entry_duracion, label_duracion_nuevo, btn_guardar_nuevo))

    entry_duracion.bind('<KeyRelease>', 
        lambda event: validar_entry_numerico(
            entry_duracion, 
            label_duracion_nuevo, 
            btn_guardar_nuevo, 
            tipo='int',
            mensaje_error='Duración incorrecta, debe ser un número entero'
            )
        )

    # validación de fecha al perder foco
    entry_fecha.bind('<FocusOut>', lambda event: validar_fecha(entry_fecha))


# Pantalla principal 
def p_principal(conn, usuario):
    """
    Función: Lanza la ventana principal de la aplicación con todas las pestañas.
    Parámetros:
        . conn    -> conexión a la BBDD
        . usuario -> objeto Usuario autenticado
    Retorna:
        Sin retorno, abre la ventana principal con pestañas y menú
    Detalles:
        - Crea un Tk root con título y tamaño fijo.
        - Añade un Notebook con pestañas: Agua, Sueño, Pasos, Ejercicio.
        - Si el usuario tiene acceso administrador, añade pestaña Usuario.
        - Configura barra de menú con opción de salir.
        - Ejecuta el bucle principal de Tkinter.
    """
    root = tk.Tk()
    root.title('Registro diario de hábitos saludables')
    root.geometry('800x900')

    notebook = ttk.Notebook(root)
    notebook.pack(expand=True, fill='both')

    # Crear pestañas y delegar a funciones
    frame_agua = ttk.Frame(notebook)
    notebook.add(frame_agua, text='Agua')
    tab_agua(frame_agua, usuario, conn)

    frame_suenyo = ttk.Frame(notebook)
    notebook.add(frame_suenyo, text='Sueño')
    tab_suenyo(frame_suenyo,  usuario, conn)

    frame_pasos = ttk.Frame(notebook)
    notebook.add(frame_pasos, text='Pasos')
    tab_pasos(frame_pasos,  usuario, conn)
    frame_ejercicio = ttk.Frame(notebook)
    notebook.add(frame_ejercicio, text='Ejercicio')
    tab_ejercicio(frame_ejercicio,  usuario, conn)

    if usuario.acceso == 1: # sólo master tiene acceso a pestaña usuario
        frame_usuario = ttk.Frame(notebook)
        notebook.add(frame_usuario, text='Usuario')
        tab_usuario(frame_usuario,  usuario, conn)


    # crear la barra de menus
    menu_bar = tk.Menu(root)

    # menu archivo
    menu_archivo = tk.Menu(menu_bar,tearoff=0)

    menu_archivo.add_command(
    label ='Salir',
    command=salir
    )

    # añadir el menu archivo a la barra de menu
    menu_bar.add_cascade(
        label='Archivo',
        menu= menu_archivo
    )
    root.config(menu=menu_bar)    
    
    root.mainloop()

# función para salir del menú
def salir():
    """
    Función: Cierra la aplicación tras confirmación del usuario.
    Parámetros:
        Ninguno
    Retorna:
        Sin retorno, destruye la ventana principal si el usuario confirma
    """
    if messagebox.askyesno('Salir','Deseas salir de la aplicación'):
         tk._default_root.destroy()