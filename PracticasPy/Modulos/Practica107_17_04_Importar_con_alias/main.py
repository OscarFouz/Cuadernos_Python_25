'''
 4  Importar con alias

Crea un módulo `conversiones.py` con dos funciones:

* `celsius_a_fahrenheit(c)`
* `fahrenheit_a_celsius(f)`

Importa el módulo con un alias (`conv`) y úsalo en un programa principal.
'''

import conversiones as conv

# grados = float(input('\nIntroduce un número de grados de tempratura:'))
grados = 33.2

faren = conv.celsius_a_farenhait(grados)

celsi = conv.farenhait_a_celsius(grados)


print(f'{grados} °C son {faren} °F')
print(f'{grados} °F son {celsi} °C')
