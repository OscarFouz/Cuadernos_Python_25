'''
1 Conversor de unidades
Crea un módulo llamado `conversor.py` que contenga funciones para convertir:

* Kilómetros a millas.
* Grados Celsius a Fahrenheit.
* Euros a dólares (usa un valor fijo para el cambio).

Luego, desde un programa principal `main.py`, importa el módulo y muestra un pequeño menú que permita al usuario elegir qué tipo de conversión quiere hacer.

'''
import conversor as cv

menu = ['Celsius a Farenhait','Farenhait a Celsius','Euro a Dolar','Dolar a Euro','Kilometro a Milla','Milla a Kilometro','Salir']
titulo = 'Conversiones'
control = True


while control:
    cv.pinta_menu_lista(menu,titulo)

    opcion = input ('\nIntroduzca la opción deseada: ')    
    cv.borra()
    
    match opcion:
        case '1':
            valor = float(input('\nIntroduzca los grados celsius a convetir: '))
            res = cv.celsius_a_farenhait(valor)
            print(f'\n{valor} grados celsius son {res:.2f} farenhait')
        case '2':
            valor = float(input('\nIntroduzca los grados farenhait a convetir: '))
            res = cv.farenhait_a_celsius(valor)
            print(f'\n{valor} grados farenhait son {res:.2f} celsius')   
        case '3':
            valor = float(input('\nIntroduzca los Euros a convetir: '))
            res = cv.euro_a_dolar(valor)
            print(f'\n{valor} euros son {res:.2f} dolares')
        case '4':
            valor = float(input('\nIntroduzca los dolares a convetir: '))
            res = cv.dolar_a_euro(valor)
            print(f'\n{valor} dolares son {res:.2f} euros')
        case '5':
            valor = float(input('\nIntroduzca los kilómetros a convetir: '))
            res = cv.kilometro_a_milla(valor)
            print(f'\n{valor} kilómetros son {res:.2f} millas')
        case '6':
            valor = float(input('\nIntroduzca las millas a convetir: '))
            res = cv.milla_a_kilometro(valor)
            print(f'\n{valor} millas son {res:.2f} kilometros')
        case '7':
            print(f'\nHa salido de la aplicación\n')      
            control = False
        case _:
            print(f'\nLa opcion "{opcion}" entrada no es válida')    


