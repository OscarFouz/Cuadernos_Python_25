'''
17. Miniprojecte mòduls
Manel Plaza
•
17 oct
- Miniproyecto Integrador 
Sistema de Reservas de Hotel

- Objetivo

Diseñar un programa modular en Python que gestione las reservas de un pequeño hotel.

El sistema debe permitir registrar, consultar y cancelar reservas.

---

- Estructura del proyecto

```
sistema_hotel/
│
├── main.py
├── reservas.py
├── habitaciones.py
└── utils.py
```

---

- Enunciado

El hotel dispone de  5 habitaciones , numeradas del 1 al 5.

Cada reserva contiene:

* Nombre del cliente
* Número de habitación
* Número de noches

El sistema debe permitir:

1. Mostrar habitaciones disponibles
2. Registrar una nueva reserva
3. Consultar todas las reservas activas
4. Cancelar una reserva por nombre de cliente
5. Salir del programa

La información se almacenará en memoria (lista o diccionario) durante la ejecución.
'''

import utils as ut
import habitaciones as hb
import reservas as rv

# declaración variables
control = True
lista = ['Mostrar habitaciones disponibles','Registrar una nueva reserva','Consultar todas las reservas activas','Cancelar una reserva por nombre de cliente','Salir']
titulo = 'Gestión habitaciones'
lista_re = ['Borrar reserva', 'Cerrar reserva']
titulo_re = 'Opciones de reservas'
habitaciones = {}
reservas = {}
num_habitaciones = 5
# cargas iniciales
ut.borra()
hb.carga_habitaciones(num_habitaciones,habitaciones)

# programa principal

while control:

    ut.pinta_menu_lista(titulo,lista)

    opcion = input('\nIntroduzca la opción a ejecutar: ')
    ut.borra()

    match opcion:
        case '1':
            hb.pinta_dic_habitacion(habitaciones)
        case '2':
            rv.nueva_reserva(habitaciones,reservas)
        case '3':
            rv.pinta_dic_reservas(reservas)
        case '4':
            rv.pinta_dic_reservas(reservas)
            ut.pinta_menu_lista(titulo_re,lista_re)
            opci = input('\nElija opción ')
            nombre = input('Elija el nombre de la reserva a cancelar ')
            match opci:
                case '1':
                    rv.eliminar_reserva(reservas,nombre,'habitacion')
                case '2':
                    rv.modificar_reserva(reservas,nombre,'habitacion','activo')
                case _:
                    print(f'Opción "{opci}" no contemplada')
        case '5':
            print('\nHa salido de la aplicación\n')
            control = False
        case _:
            print(f'La opcion {opcion} introducida no está contemplada en el menú')