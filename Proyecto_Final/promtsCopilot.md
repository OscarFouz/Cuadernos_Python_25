

# Prompts y Consultas para Registro diario de hábitos saludables

#### Prompt

Necessito una pantalla que tenga 5 pestañas de nombre Usuario,Agua,Sueño,Pasos,Ejercicio en cada una de elles habrá una etiqueta con el texto Fecha y un combo que se llenará a partir de una query a la bbdd que le pasa la conexion la query es tipo select xxxxx from tabla where usuario = xxxx con Tkinter

#### Respuesta

import tkinter as tk
from tkinter import ttk

Función auxiliar para obtener fechas desde la BD

def obtener_fechas(conn, tabla, campo_usuario, id_usuario):
    cursor = conn.cursor()
    cursor.execute(f"SELECT fecha FROM {tabla} WHERE {campo_usuario} = ?", (id_usuario,))
    resultados = cursor.fetchall()
    return [r[0] for r in resultados]

--- Funciones para cada pestaña ---

def tab_usuario(frame, conn, usuario):
    tk.Label(frame, text="Fecha:").pack(pady=5)
    fechas = obtener_fechas(conn, "usuario", "id_user", usuario)
    ttk.Combobox(frame, values=fechas, state="readonly").pack(pady=5)

def tab_agua(frame, conn, usuario):
    tk.Label(frame, text="Fecha:").pack(pady=5)
    fechas = obtener_fechas(conn, "agua", "id_user_agua", usuario)
    ttk.Combobox(frame, values=fechas, state="readonly").pack(pady=5)

def tab_suenyo(frame, conn, usuario):
    tk.Label(frame, text="Fecha:").pack(pady=5)
    fechas = obtener_fechas(conn, "suenyo", "id_user_suenyo", usuario)
    ttk.Combobox(frame, values=fechas, state="readonly").pack(pady=5)

def tab_pasos(frame, conn, usuario):
    tk.Label(frame, text="Fecha:").pack(pady=5)
    fechas = obtener_fechas(conn, "paso", "id_user_paso", usuario)
    ttk.Combobox(frame, values=fechas, state="readonly").pack(pady=5)

def tab_ejercicio(frame, conn, usuario):
    tk.Label(frame, text="Fecha:").pack(pady=5)
    fechas = obtener_fechas(conn, "ejercicio", "id_user_ejer", usuario)
    ttk.Combobox(frame, values=fechas, state="readonly").pack(pady=5)

--- Ventana principal ---

def p_principal(conn, usuario):
    root = tk.Tk()
    root.title("Registro diario de hábitos saludables")
    root.geometry("800x600")

    notebook = ttk.Notebook(root)
    notebook.pack(expand=True, fill="both")

    # Crear pestañas y delegar a funciones
    frame_usuario = ttk.Frame(notebook)
    notebook.add(frame_usuario, text="Usuario")
    tab_usuario(frame_usuario, conn, usuario)

    frame_agua = ttk.Frame(notebook)
    notebook.add(frame_agua, text="Agua")
    tab_agua(frame_agua, conn, usuario)

    frame_suenyo = ttk.Frame(notebook)
    notebook.add(frame_suenyo, text="Sueño")
    tab_suenyo(frame_suenyo, conn, usuario)

    frame_pasos = ttk.Frame(notebook)
    notebook.add(frame_pasos, text="Pasos")
    tab_pasos(frame_pasos, conn, usuario)

    frame_ejercicio = ttk.Frame(notebook)
    notebook.add(frame_ejercicio, text="Ejercicio")
    tab_ejercicio(frame_ejercicio, conn, usuario)

    root.mainloop()

###### Explicación

* `ttk.Notebook`: crea el contenedor de pestañas.
* Cada pestaña se construye en una función independiente (`tab_usuario`, `tab_agua`, etc.).
* En cada pestaña se añade:
  * Una etiqueta  **"Fecha"** .
  * Un **Combobox** con las fechas obtenidas de la query SQL:
    sql

    ```
    SELECTfecha FROM<tabla>WHERE<campo_usuario>=<id_usuario>;
    ```
* La función `obtener_fechas` es genérica y sirve para cualquier tabla, solo cambiando parámetros.

#### Prompt

Como saber la fecha de hoy en python y como restarle 7 dias

#### Respuesta

En Python puedes trabajar con fechas usando el módulo `datetime`.

```
fromdatetime importdatetime, timedelta

# Obtener la fecha de hoy
hoy = datetime.now().date()
print("Hoy es:", hoy)   # Ejemplo: 2025-11-25

# Restar 7 días
hace_7_dias = hoy - timedelta(days=7)
print("Hace 7 días fue:", hace_7_dias)   # Ejemplo: 2025-11-18
```

**Explicación:**

* `datetime.now().date()` devuelve la fecha actual en formato `YYYY-MM-DD`.
* `timedelta(days=7)` representa un intervalo de 7 días.
* Restando ese intervalo a la fecha actual (`hoy - timedelta(days=7)`) obtienes la fecha de hace una semana.

#### Prompt

Necesito poner un radiobutton en cada pestaña para separar los datos de consulta y nuevos comoo se hace con tkinter que me responderias Necesito poner un radiobutton en cada pestaña para separar los datos de consulta y nuevos.

#### Respuesta

En **Tkinter** los *radio buttons* se implementan con `tk.Radiobutton`.
Para que funcionen como grupo (solo uno activo a la vez), se les asigna la misma variable (`tk.StringVar` o `tk.IntVar`).
En tu caso, cada pestaña puede tener su propio grupo de radio buttons para elegir entre **Consulta** y  **Nuevo** .

python

```
importtkinter astk
fromtkinter importttk

defcrear_pestana(frame):
    # Variable asociada al grupo de radio buttons
    modo_var = tk.StringVar(value="consulta")

    # Radio button para "Consulta"
    tk.Radiobutton(frame, text="Consulta", variable=modo_var, value="consulta").pack(anchor="w", pady=5)

    # Radio button para "Nuevo"
    tk.Radiobutton(frame, text="Nuevo", variable=modo_var, value="nuevo").pack(anchor="w", pady=5)

    # Ejemplo de etiqueta Día
    tk.Label(frame, text="Fecha:").pack(pady=5)
    tk.Entry(frame).pack(pady=5)

    returnmodo_var

defp_principal():
    root = tk.Tk()
    root.title("Registro diario de hábitos saludables")
    root.geometry("800x600")

    notebook = ttk.Notebook(root)
    notebook.pack(expand=True, fill="both")

    pestañas= ["Usuario", "Agua", "Sueño", "Pasos", "Ejercicio"]

    fornombre inpestañas:
        frame = ttk.Frame(notebook)
        notebook.add(frame, text=nombre)
        crear_pestana(frame)

    root.mainloop()

p_principal()
```

###### Explicación

* `tk.Radiobutton`: crea el botón de opción.
* `variable=modo_var`: asegura que ambos botones pertenecen al mismo grupo.
* `value="consulta"`** / **`value="nuevo"`: define qué valor se guarda en la variable según la selección.
* Cada pestaña tiene su propio `StringVar`, así la selección de una pestaña no afecta a las demás.
* Con `modo_var.get()` puedes saber si el usuario eligió **consulta** o **nuevo** en esa pestaña.

#### Prompt

Y añadir una función en el radiobuutton para modficar los elementos de los frames dependiendo de en cual estás como se incluye

#### Repuesta

Para que los **radiobuttons** no solo cambien el valor de la variable, sino que además  **modifiquen los elementos del frame según el modo elegido (consulta/nuevo)** , lo que se hace es añadir un **command** en cada `Radiobutton`. Ese `command` llama a una función que recibe el valor actual y actualiza los widgets del frame.

###### Ejemplo

python

```
importtkinter astk
fromtkinter importttk

defcambiar_modo(frame, modo_var):
    # Limpia el frame antes de añadir nuevos elementos
    forwidget inframe.winfo_children():
        widget.destroy()

    # Vuelve a poner los radiobuttons
    tk.Radiobutton(frame, text="Consulta", variable=modo_var, value="consulta",
                   command=lambda: cambiar_modo(frame, modo_var)).pack(anchor="w", pady=5)
    tk.Radiobutton(frame, text="Nuevo", variable=modo_var, value="nuevo",
                   command=lambda: cambiar_modo(frame, modo_var)).pack(anchor="w", pady=5)

    # Dependiendo del modo, añadimos widgets distintos
    ifmodo_var.get() == "consulta":
        tk.Label(frame, text="Modo Consulta").pack(pady=10)
        tk.Label(frame, text="Fecha:").pack(pady=5)
        ttk.Combobox(frame, values=["2025-11-20", "2025-11-21"]).pack(pady=5)
    else:
        tk.Label(frame, text="Modo Nuevo").pack(pady=10)
        tk.Label(frame, text="Fecha:").pack(pady=5)
        tk.Entry(frame).pack(pady=5)
        tk.Label(frame, text="Intensidad:").pack(pady=5)
        ttk.Combobox(frame, values=["Baja", "Moderada", "Alta"]).pack(pady=5)

defcrear_pestana(frame):
    modo_var = tk.StringVar(value="consulta")
    cambiar_modo(frame, modo_var)  # Inicializa con modo consulta
    returnmodo_var

defp_principal():
    root = tk.Tk()
    root.title("Registro diario de hábitos saludables")
    root.geometry("800x600")

    notebook = ttk.Notebook(root)
    notebook.pack(expand=True, fill="both")

    pestañas= ["Usuario", "Agua", "Sueño", "Pasos", "Ejercicio"]

    fornombre inpestañas:
        frame = ttk.Frame(notebook)
        notebook.add(frame, text=nombre)
        crear_pestana(frame)

    root.mainloop()

p_principal()
```

###### Explicación

* Cada `Radiobutton` tiene un `command` que llama a `cambiar_modo`.
* `cambiar_modo` destruye los widgets actuales del frame (`frame.winfo_children().destroy()`) y vuelve a dibujar los elementos según el modo seleccionado.
* Así, al cambiar entre **Consulta** y  **Nuevo** , el contenido del frame se actualiza dinámicamente.
* Cada pestaña tiene su propia variable `modo_var`, por lo que funcionan de manera independiente.

#### Prompt

**"Cómo se detecta que un combo ha cambiado para ejecutar un método y cómo lo integro en una pestaña."**

#### Respuesta

En  **Tkinter** , los `ttk.Combobox` permiten detectar cambios mediante el **evento virtual** `<<ComboboxSelected>>`.
Cuando el usuario selecciona un valor distinto, se dispara ese evento y puedes asociarlo a una función con `.bind()`.

###### Ejemplo integrado en una pestaña

python

```
importtkinter astk
fromtkinter importttk

defon_combo_change(event):
    valor = event.widget.get()   # obtiene el valor seleccionado
    print("El combo cambió, nuevo valor:", valor)
    # Aquí puedes llamar a tu método de actualización de labels, gráficos, etc.

defcrear_pestana(frame, valores):
    tk.Label(frame, text="Fecha:").pack(pady=5)
    combo = ttk.Combobox(frame, values=valores, state="readonly")
    combo.pack(pady=5)

    # Detectar cambio en el combo
    combo.bind("<<ComboboxSelected>>", on_combo_change)

defp_principal():
    root = tk.Tk()
    root.title("Ejemplo con Combobox")
    root.geometry("400x300")

    notebook = ttk.Notebook(root)
    notebook.pack(expand=True, fill="both")

    # Crear pestaña Agua con combo
    frame_agua = ttk.Frame(notebook)
    notebook.add(frame_agua, text="Agua")
    crear_pestana(frame_agua, ["2025-11-20", "2025-11-21", "2025-11-22"])

    root.mainloop()

p_principal()
```

###### Explicación

* `combo.bind("<<ComboboxSelected>>", on_combo_change)`: enlaza el evento de cambio con la función `on_combo_change`.
* `event.widget.get()`: obtiene el valor actual del combo.
* Puedes usar ese valor para actualizar **labels, gráficos o consultas a la BBDD** dentro de la pestaña correspondiente.
* Cada pestaña puede tener su propio combo y su propia función de actualización, o puedes usar una función genérica que reciba el frame y el valor seleccionado.

#### Prompt

**"Cómo integro un gráfico de matplotlib en una pestaña de Tkinter."**

#### Respuesta

Para integrar un gráfico de **matplotlib** dentro de una pestaña de Tkinter, se utiliza el módulo `FigureCanvasTkAgg` de `matplotlib.backends.backend_tkagg`. Este objeto permite renderizar la figura directamente en un `Frame` o `Notebook`.

###### Ejemplo integrado en una pestaña

python

```
importtkinter astk
fromtkinter importttk
frommatplotlib.figure importFigure
frommatplotlib.backends.backend_tkagg importFigureCanvasTkAgg

defcrear_pestana_con_grafico(frame):
    # Crear figura de matplotlib
    fig = Figure(figsize=(4, 3), dpi=100)
    ax = fig.add_subplot(111)
    ax.plot([1, 2, 3, 4], [10, 20, 25, 30], marker="o")
    ax.set_title("Ejemplo de gráfico")
    ax.set_xlabel("X")
    ax.set_ylabel("Y")

    # Integrar la figura en Tkinter
    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack(expand=True, fill="both")

defp_principal():
    root = tk.Tk()
    root.title("Integrar matplotlib en Tkinter")
    root.geometry("800x600")

    notebook = ttk.Notebook(root)
    notebook.pack(expand=True, fill="both")

    # Crear pestaña con gráfico
    frame_grafico = ttk.Frame(notebook)
    notebook.add(frame_grafico, text="Gráfico")
    crear_pestana_con_grafico(frame_grafico)

    root.mainloop()

p_principal()
```

###### Explicación

* `Figure`: crea la figura de matplotlib.
* `add_subplot(111)`: añade un eje al gráfico.
* `FigureCanvasTkAgg(fig, master=frame)`: renderiza la figura dentro del frame de Tkinter.
* `canvas.get_tk_widget().pack(...)`: coloca el widget del gráfico en la pestaña.
* Puedes añadir más pestañas y reutilizar esta lógica para mostrar diferentes gráficos según los datos de tu base de datos.

#### Prompts genericos

He utilizado prompts del tipo 

Dime cual es el error que proboca este mensaje: XXXXXXXXXXXXXXXX

Documenta esta funcion con estructura Función: que hace Parámetros: parámetros de entrada. Retorno: Cual es el retorno de la función y si no lo tiene que hace
