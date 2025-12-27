'''
1  Importar y usar un módulo estándar

Crea un programa que muestre la fecha y hora actual utilizando el módulo `datetime`.

'''

import datetime as dt 

ahora = dt.datetime.now()
print(f'fecha y hora {ahora}')