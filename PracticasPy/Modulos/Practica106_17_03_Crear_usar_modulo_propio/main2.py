'''
Crea un módulo llamado `operaciones.py` con funciones `sumar(a, b)` y `restar(a, b)`.

Desde un archivo `main.py`, importa el módulo y usa ambas funciones.

'''

import operaciones as opera

print('hola esto siempre')

if __name__ == '__main__':
    print(f'Desde main _La suma de 1 + 2 = {opera.sumar(1,2)} Y 6 - 2 = {opera.restar(6,2)}')