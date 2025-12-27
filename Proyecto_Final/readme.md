# Registro diario de hábitos saludables con Tkinter, SQLite y Matplotlib

## Descripción

Este proyecto contiene una **aplicación de seguimiento de hábitos saludables en Python** con interfaz gráfica en **Tkinter** y persistencia en **SQLite**.

La aplicación permite gestionar cuatro aspectos clave de la salud:

1. **Pasos**: registro diario de actividad física.
2. **Agua**: control de la ingesta de líquidos.
3. **Sueño**: seguimiento de horas de descanso.
4. **Ejercicio**: registro de rutinas deportivas.

El menú incluye:

- Comando de salida de la aplicación

Cada pestaña incluye:

- Entrada de datos con validación en tiempo real.
- Boton para **Guardar**
- Visualización de datos históricos mediante **gráficas dinámicas** con Matplotlib.
- Persistencia automática en la base de datos `gestor_personal.db`.

---

## Requisitos

Instalación de librerías adicionales:

- Python 3.8 o superior
- Librerías:
  - `tkinter` (incluida en Python)
  - `sqlite3` (incluida en Python)
  - `pandas` (para análisis de datos)
  - `matplotlib` (para visualización)
  - `numpy` (para cálculo de estadísticas)

`SQLite` viene integrado en Python, no requiere instalación adicional

## Uso

- El proyecto se abre con una pantalla de login.
- Si el login realizado es correcto se abre la ventana principal que mostrará cuatro pestañas:
  - `Pasos` → registrar número de pasos diarios.
  - `Agua` → registrar litros de agua consumidos.
  - `Sueño` → registrar horas de sueño.
  - `Ejercicio` → registrar minutos de actividad física.
- Si el lógin lo hace un usuario con acceso 1 'Total' en la tabla de usuarios
  - `Usuarios` → Modificación y creación de usuarios

## En cada pestaña:

Hay un Radio button que enseña o esconde dos frames

### Frame consulta

* Contiene los datos y gráficos del usuario logueado.
* Incluye un **combo** que carga las fechas registradas para la pestaña del usuario logueado.
* El combo actúa como  **filtro** : al cambiar la fecha, se actualiza la información mostrada en las  **labels** .
* Las labels se rellenan con datos extraídos directamente de la  **BBDD** .
* Se muestran **gráficos** que representan los registros del usuario.

### Frame nuevo

* Permite la  **entrada y modificación de datos** .
* Incluye un **combo de fechas** para seleccionar el día a registrar o modificar.
* Las **labels dinámicas** se actualizan tras guardar o modificar, mostrando datos extraídos de la  **BBDD** .
* Al pulsar el  **botón Guardar** :
  * La aplicación consulta la BBDD para comprobar si el registro ya existe.
  * Si existe → pregunta si se quiere  **modificar** .
  * Si no existe → inserta el  **nuevo registro** .

| Pestaña    | Elementos principales           | Descripción                                                                                                                                                |
| ----------- | ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Agua        | Frame consulta                  | Muestra litros consumidos por día, combobox de fechas, resumen y gráficos                                                                                 |
|             | Frame nuevo                     | Formulario con fecha, litros, validación en tiempo real, botón guardar                                                                                    |
|             | Funciones asociadas             | cambiar_modo_agua, mostrar_resumen_agua, guardar_nuevo_agua, validar_y_actualizar_litros, limpia_nuevo, mostrar_grafico_medias_agua                         |
| ----------- | ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Sueño      | Frame consulta                  | Muestra horas y calidad por día, combobox de fechas, resumen y gráficos                                                                                   |
|             | Frame nuevo                     | Formulario con fecha, horas, calidad, validación en tiempo real, botón guardar                                                                            |
|             | Funciones asociadas             | cambiar_modo_suenyo, mostrar_resumen_suenyo, guardar_nuevo_suenyo, validar_y_actualizar_horas, limpia_nuevo, mostrar_grafico_medias_suenyo                  |
| ----------- | ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Pasos       | Frame consulta                  | Muestra pasos y distancia por día, combobox de fechas, resumen y gráficos                                                                                 |
|             | Frame nuevo                     | Formulario con fecha, pasos, cálculo automático de distancia, botón guardar                                                                              |
|             | Funciones asociadas             | cambiar_modo_pasos, mostrar_resumen_pasos, guardar_nuevo_pasos, validar_y_actualizar_distancia, limpia_nuevo, mostrar_grafico_medias_pasos                  |
| ----------- | ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Ejercicio   | Frame consulta                  | Muestra duración, actividad e intensidad por día, combobox de fechas, resumen y gráficos                                                                 |
|             | Frame nuevo                     | Formulario con fecha, duración, actividad, intensidad, validación, botón guardar                                                                         |
|             | Funciones asociadas             | cambiar_modo_ejercicio, mostrar_resumen_ejercicio, guardar_nuevo_ejercicio, validar_y_actualizar_duracion, limpia_nuevo, mostrar_grafico_medias_ejercicio   |
| ----------- | ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Usuario     | Frame gestión usuarios         | Solo accesible si acceso=1. Permite registrar, modificar y listar usuarios                                                                                  |
|             | Funciones asociadas             | registrar_usuario, modificar_usuario, cambiar_modo, guardar_general, obtener_usuarios, cargar_datos_usuario, verificar, intentar_login                      |
| ----------- | ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |

## Estructura de la Base de Datos

SQLite crea un archivo gestor_personal.db con cinco tablas principales:

Tabla	Campos	Descripción de campos

| Tabla      | Campo            | Descripción                                                                   |
| ---------- | ---------------- | ------------------------------------------------------------------------------ |
| usuario    | id_user          | Clave primaria, autoincremento                                                 |
|            | usuario          | Nombre del usuario                                                             |
|            | password         | Password, se guarda codificado                                                 |
|            | acceso           | Acceso (0 por defecto). Da acceso a la pestaña usuarios si es 1               |
|            | activo           | 1 por defecto, indica si el usuario está activo                               |
| ---------- | ---------------- | ------------------------------------------------------------------------------ |
| ejercicio  | id               | Clave primaria                                                                 |
|            | id_user_ejer     | Clave foránea con id_user                                                     |
|            | fecha            | Formato YYYY-MM-DD                                                             |
|            | id_actividad     | Clave foránea con id_actividad                                                |
|            | duracion_minutos | Valor entero                                                                   |
|            | id_intensidad    | Clave foránea con id_intensidad                                               |
| ---------- | ---------------- | ------------------------------------------------------------------------------ |
| suenyo     | id               | Clave primaria, autoincremento                                                 |
|            | id_user_suenyo   | Clave foránea con id_user                                                     |
|            | fecha            | Formato YYYY-MM-DD                                                             |
|            | horas            | Valor introducido por el usuario                                               |
|            | id_calidad       | Clave foránea con id_calidad                                                  |
| ---------- | ---------------- | ------------------------------------------------------------------------------ |
| paso       | id               | Clave primaria, autoincremento                                                 |
|            | id_user_paso     | Clave foránea con id_user                                                     |
|            | fecha            | Formato YYYY-MM-DD                                                             |
|            | pasos            | Valor introducido por el usuario                                               |
|            | distancia        | Valor calculado (paso = 80 cm)                                                 |
| ---------- | ---------------- | ------------------------------------------------------------------------------ |
| agua       | id               | Clave primaria, autoincremento                                                 |
|            | id_user_agua     | Clave foránea con id_user                                                     |
|            | fecha            | Formato YYYY-MM-DD                                                             |
|            | cantidad_litros  | Valor introducido por el usuario                                               |
| ---------- | ---------------- | ------------------------------------------------------------------------------ |

### Cuatro tablas auxiliares

| Tabla      | Campos                    | Valores de ejemplo        |
| ---------- | ------------------------- | ------------------------- |
| acceso     | id_acceso, acceso         | Total, Individual         |
| actividad  | id_actividades, actividad | Andar, Correr, Fútbol... |
| intensidad | id_intensidad, intensidad | Baja, Moderada, Media...  |
| calidad    | id_calidad, calidad       | Buena, Regular, Mala      |

## Documentación

Cada función incluye **docstrings uniformes** para facilitar la comprensión y el mantenimiento.

## Posibles mejoras

* Añadir exportación a **PDF o Excel** de los registros
* Añadir alertas (ejemplo: recordatorio de beber agua)
* Mejorar las gráficas con **estilos personalizados**
* Actualización de los gráficos automñaticamente si cambian los datos

## Licencia

Última revisión: Noviembre 2025
Desarrollo y maquetación por Oscar.
