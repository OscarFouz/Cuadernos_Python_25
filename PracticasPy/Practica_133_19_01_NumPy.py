'''
NumPy

1. Crea un array de 50 números aleatorios entre 10 y 100.
2. Calcula la media, el máximo, el mínimo y la desviación estándar.
3. Filtra los valores que sean mayores que la media.
'''
# imports
import numpy as np

arr = np.random.randint(10, 100, 50)
media = arr.mean()
mask = arr > media

print (arr)
print(f'La media es {media}')
print(f'El máximo es {arr.max()}')
print(f'El mínimo es {arr.min()}')
print(f'La desviación es  {arr.std()}')
print(f'Los valores superiores a la media "{media}" son {arr[mask]}')
