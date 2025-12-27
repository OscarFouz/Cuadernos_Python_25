'''
 2 Cálculo de áreas
Crea un módulo `areas.py` con las siguientes funciones:

* `area_cuadrado(lado)`
* `area_rectangulo(base, altura)`
* `area_circulo(radio)`

Desde un archivo `main.py`, pide al usuario qué figura quiere calcular y los datos necesarios. Muestra el resultado usando las funciones del módulo.
'''

from areas import area_circulo, area_cuadrado,area_rectangulo,pinta_menu_lista,borra

menu = ['Área cuadrado','Área rectángulo','Área circulo','Salir']
titulo = 'Calcular'
control = True


while control:

    pinta_menu_lista(menu,titulo)

    opcion = input ('\nIntroduzca la opción deseada: ')    

    borra()
    
    match opcion:
        case '1':
            lado = float(input('\nIntroduce el valor del lado del cuadrado para calcular su área: '))
            area_cuadrado(lado)
        case '2':
            base = float(input('\nIntroduce el valor de la base del rectángulo para calcular su área: '))
            altura = float(input('\nIntroduce el valor de la altura del rectángulo para calcular su área: '))
            area_rectangulo(base,altura)
        case '3':
            radio = float(input('\nIntroduce el valor del radio del circulo para calcular su área: '))
            area_circulo(radio)  
        case '4':
            print(f'\nHa salido de la aplicación\n')      
            control = False
        case _:
            print(f'\nLa opcion "{opcion}" entrada no es válida')    
