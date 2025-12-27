'''
Ejercicio 2 Limpieza y análisis de datos

Enunciado

Tienes un diccionario con datos de alumnos:

```python
datos = {
    "Nombre": ["Ana", "Luis", "Marta", "Juan", "Pedro", None],
    "Edad": [23, 35, None, 19, 22, 28],
    "Nota": [7.5, 8.2, 6.9, None, 9.1, 7.0]
}
```

1. Crea un DataFrame.
2. Elimina las filas con nombres vacíos.
3. Rellena los valores faltantes de edad con la  media.
4. Rellena los valores faltantes de nota con  0 .
5. Dibuja un diagrama de barras con las notas de cada alumno.
'''
# imports
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


df = pd.DataFrame({
   "Nombre": ["Ana", "Luis", "Marta", "Juan", "Pedro", None],
   "Edad": [23, 35, None, 19, 22, 28],
   "Nota": [7.5, 8.2, 6.9, None, 9.1, 7.0]
})
print(f'el df original es  \n{df}')

# borrar filas con campos vacios
# df = df.dropna()
# borrar filas con todos los campos vacios 
# df = df.dropna(how='all')
# borrar columnas con valores vacios
# df = df.dropna(axis=1)
# borrar columnas con todos los valores vacios
# df = df.dropna(axis=1, how='all')
# Eliminar NaN de una columna concreta
# df['columna'] = df['columna'].dropna()

df = df.dropna(subset=['Nombre'])

print(f'el df es con dropna nombre es \n{df}')

media = round(df['Edad'].mean(),2)
print(f'\nLa media es: {media}')
df['Edad'].fillna(media, inplace=True)

print(f'el df es con fillna edad es \n{df}')

df['Nota'].fillna(0, inplace=True)

print(f'el df es con fillna nota es \n{df}')

plt.bar(df['Nombre'],df['Nota'], color='yellow')   # color aplicado aquí
plt.title('Notas por alumno')
plt.xlabel('Nota')
plt.ylabel('Nombre')
plt.grid(True)
plt.show()

