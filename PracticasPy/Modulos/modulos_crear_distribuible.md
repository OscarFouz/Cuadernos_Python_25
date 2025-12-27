Ir al contenido principal
Google Classroom
Classroom
Algorísmica i programació amb Python
Inicio
Calendar
Cursos en los que te has inscrito
Tareas pendientes
A
Algorísmica i programació amb Python
Clases archivadas
Ajustes
Tutorial per crear un paquet distribuible
Tutorial per crear un paquet distribuible
Manel Plaza
•
19:28

13-modulos-crear-distribuible.md
Texto
Comentarios de la clase

Añade un comentario de clase…

# 🧩 Ejercicio guiado – Crear y distribuir tu propio paquete

En este ejercicio vas a crear un  **paquete de Python distribuible** , instalarlo localmente con `pip`, probarlo y finalmente desinstalarlo.

## 🪜 Paso 1: Crear la estructura del proyecto

Crea una carpeta principal llamada `saludos_paquete` y dentro de ella la siguiente estructura:

```
saludos_paquete/
├── saludo/
│   ├── __init__.py
│   └── mensajes.py
└── setup.py
```

---

## 🪜 Paso 2: Crear el módulo principal

Edita el archivo `mensajes.py` dentro de la carpeta `saludo`:

```python
# saludo/mensajes.py

def hola(nombre):
    return f"¡Hola, {nombre}! Bienvenido al curso de Python."

def adios(nombre):
    return f"Adiós, {nombre}. ¡Hasta la próxima!"
```

---

## 🪜 Paso 3: Crear el archivo `__init__.py`

Dentro de la misma carpeta (`saludo`), crea un archivo `__init__.py` con este contenido:

```python
# saludo/__init__.py

from .mensajes import hola, adios
```

Esto hace que puedas acceder directamente a las funciones desde el paquete sin tener que importar `mensajes`.

---

## 🪜 Paso 4: Crear el archivo `setup.py`

En la raíz del proyecto (donde está la carpeta `saludo`), crea el archivo `setup.py`:

```python
# setup.py
from setuptools import setup, find_packages

setup(
    name="saludo",
    version="1.0.0",
    author="Manu Place",
    author_email="manuplace@example.com",
    description="Un paquete de ejemplo que muestra mensajes de saludo y despedida",
    packages=find_packages(),
)
```

---

## 🪜 Paso 5: Crear el paquete distribuible

Abre una terminal dentro de la carpeta `saludos_paquete` y ejecuta:

```bash
python setup.py sdist
```

Esto generará una carpeta `dist/` con un archivo comprimido `.tar.gz` o `.zip`:

```
dist/
└── saludo-1.0.0.tar.gz
```

---

## 🪜 Paso 6: Instalar el paquete localmente

Instala tu propio paquete en el sistema con:

```bash
pip install dist/saludo-1.0.0.tar.gz
```

✅ Si todo ha ido bien, tu paquete ya estará disponible desde cualquier lugar.

---

## 🪜 Paso 7: Probar el paquete instalado

Abre una consola de Python y prueba tu paquete:

```python
import saludo

print(saludo.hola("Manu"))
print(saludo.adios("Manu"))
```

Salida esperada:

```
¡Hola, Manu! Bienvenido al curso de Python.
Adiós, Manu. ¡Hasta la próxima!
```

---

## 🪜 Paso 8: Desinstalar el paquete

Cuando ya no lo necesites, puedes eliminarlo con:

```bash
pip uninstall saludo
```

Confirma la desinstalación cuando te lo pregunte (`y`).

---

## 💡 Consejos extra

* Si haces cambios en el código, debes **recrear el paquete** y volver a instalarlo.
* Puedes publicar tu paquete en [PyPI](https://pypi.org/) para que cualquiera pueda instalarlo con `pip install`.
* Si prefieres un entorno más moderno, prueba herramientas como **Poetry** o **Flit** para automatizar el empaquetado.

---
13-modulos-crear-distribuible.md
Mostrando 13-modulos-crear-distribuible.md.