'''
2  Importar funciones específicas

Usa el módulo `math` para calcular la raíz cuadrada y el seno de un número ingresado por el usuario.

'''

import math as mt 

numero = int(input('\nIntroduce un número: '))
print(numero)
raiz = mt.sqrt(numero)
print(raiz)
seno = mt.sin(numero)
print(seno)

print(f'La raiz cuadrada de {numero} es:  {raiz} y su seno: {seno}')