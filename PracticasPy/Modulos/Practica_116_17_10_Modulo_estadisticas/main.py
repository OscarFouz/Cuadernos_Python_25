'''
Crea un módulo `estadisticas.py` con funciones:

* `media(lista)`
* `mediana(lista)`
* `mayor(lista)`
* `menor(lista)`

Desde `main.py`, pide una lista de números al usuario (separados por comas) y muestra los resultados 
usando las funciones importadas.
'''

import estadisticas

# datos = input('Introduce una lista de números enteros separados por coma:')

# # opcion 1 de carga de lista
# # lista = []
# # for n in datos:
# #     lista.append(int(n))

# # opcion 3 de carga de lista
# # lista = [int(n) for n in datos.split(',')]
    
# # opcion 3 de carga de lista   
# lista = list(map(int,datos.split(',')))


lista = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,22,33,44,55,66,77,88,99]


estadisticas.borra()
print(f'La media de la lista \n{lista} \n es:{estadisticas.media(lista)}')
print(f'El valor más alto de la lista \n{lista} \n es:{estadisticas.mayor(lista)}')
print(f'El valor más bajo de la lista \n{lista} \n es:{estadisticas.menor(lista)}')
#para lista impar
print(f'La mediana de la lista \n{lista} \n es:{estadisticas.mediana(lista)}')
#para lista par
lista = [2,3,4,5,6,7,8,9,10,11,12,13,14,15,22,33,44,55,66,77,88,99]
print(f'La mediana de la lista \n{lista} \n es:{estadisticas.mediana(lista)}')


