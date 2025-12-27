'''
5  Ejecutar código solo si el módulo es principal

Modifica el módulo `operaciones.py` del ejercicio 3 para que, si se ejecuta directamente, muestre una prueba rápida de sus funciones usando la estructura:

```python
if __name__ == "__main__":
    main()
```
'''
'''
enunciado de ejercicio 3
Crea un módulo llamado `operaciones.py` con funciones `sumar(a, b)` y `restar(a, b)`.

Desde un archivo `main.py`, importa el módulo y usa ambas funciones.

'''

import operaciones
print('fin importar')
print(__name__)
suma = operaciones.sumar(3,1)
print(suma)
    


