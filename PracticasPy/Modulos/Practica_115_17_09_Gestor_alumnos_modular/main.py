'''
5 Gestor de alumnos modular
Divide el programa en dos archivos:

* `alumnos.py` → contendrá funciones para:
  * `agregar_alumno(lista, nombre)`
  * `mostrar_alumnos(lista)`
  * `buscar_alumno(lista, nombre)`
* `main.py` → contendrá el menú con opciones que llamen a las funciones del módulo.

El programa debe permitir añadir, mostrar y buscar alumnos dentro de una lista.
'''
import alumnos as alu

listaMen = ['Agregar alumno','Mostrar alumnos','Buscar Alumno','Salir']
titulo = 'Gestor alumnos'
control = True
alu.borra()
lista = ['Andrés','Lucía','Antonio','Penélope','Anna','anna']

while control:

    alu.pinta_menu_lista(listaMen,titulo)

    opcion = input('\nIntroduzca la opción elegida: ')
    alu.borra()

    match opcion:
        case '1':
            nombre = input('\nIntroduzca el nombre del nuevo alumno: ')
            alu.agregar_alumno(nombre,lista)
        case '2':
            alu.mostrar_alumnos(lista)
        case '3':
            nombre = input('\nIntroduzca el nombre del alumno a buscar: ')
            alu.buscar_alumno(nombre,lista)
        case '4':
            print('\nHa salido de la aplicación')
            control = False   
        case _:
            print(f'\nLa opción {opcion} no es válida')             
