'''
1 Estadísticas de una matriz

Enunciado

1. Genera con NumPy una matriz de tamaño 5x5 con valores aleatorios entre  0 y 100.
2. Convierte la matriz en un DataFrame de Pandas.
3. Calcula:
   * máximo de toda la matriz
   * mínimo
   * media por columnas
   * media por filas
4. Representa un gráfico de líneas mostrando la media de cada fila
'''
# imports
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

arr = np.random.randint(0, 100, 25)
print(arr)
mtrz = arr.reshape(5,5)
print(mtrz)

df = pd.DataFrame(mtrz)
media_filas = df.mean(axis=1)

print(f'El valor máximo de la matriz con pandas es: {df.values.max()} y con numpys es: {np.max(df.values)}')
print(f'El valor mínimo de la matriz con pandas es: {df.values.min()} y con numpys es: {np.min(df.values)}')
print(f'Valor medio por columnas es:\n {df.mean(axis=0)}')
print(f'Valor medio por filas es:\n {df.mean(axis=1)}')

plt.plot(media_filas, color='pink')   # color aplicado aquí
plt.title('Media de filas')
plt.xlabel('Fila')
plt.ylabel('Media')
plt.grid(True)
plt.show()

