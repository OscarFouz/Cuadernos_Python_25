''' Pràctica 9. Miniprojecte II
    Objetivo
 GESTOR DE TAREAS
Crea un programa que funcione como un gestor de tareas en consola. El programa deberá mostrar un menú con las siguientes opciones:

1.- Añadir Tarea
El usuario introduce el nombre de la tarea
La tarea se guarda en una lista y su estado en otra lista (pendiente por defecto)
2.- Visualizar todas las tareas
Se muestran todas las tareas por pantalla, indicando si están pendientes o completadas
Se valida si hay tareas en la lista
3.- Marcar tarea como completada
Mostramos sólo las tareas pendientes de completar
El usuario indica el número de tarea a completar y se cambia el estado a completada
Se valida que existan tareas a mostrar y la tarea a completar exista
4. Salir
Se muestra un mensaje de bienvenida y se sale del programa
El menú debe repetirse hasta que el usuario seleccione la opción de salir, y se debe indicar un mensaje de error en caso de introducir una opción no contemplada.
'''
# Limpieza consola
import os
if os.name == 'nt':
    os.system('cls')
else:
    os.system('clear')

# Definición variables
tareas = []
primero_no = '['
tarea = ''
marca = '[Completada]' # 12 posiciones
texto = [1]
opcion2 = '1'
control = True


while control:
# Introducción del menú
    print('''\nOpciones
          1. Añadir Tarea
          2. Visualizar todas las tareas
          3. Marcar tarea como completada
          4. Salir
          
          ''')    
    
    opcion = input('\nIntroduzca la opción deseada: ')
    

    match opcion:
        case '1': # Introducción de tareas
            while opcion2 != '0':
                tarea = input('\nIntroduzca una tarea: ')
                texto = tarea.strip()

                if texto[:1] == primero_no: # Control de tares completaadas no se permite "[" como carácter inicial
                        print(f'\nEl nombre de una tarea no puede empezar por "{primero_no}" ')
                else: # Se añade tarea
                    tareas.append(tarea)
                # opción de volver a introducir sin salir a menú principal
                opcion2 = input('\nPulsa "0" si quieres salir,\nen caso contrario, cualquier otra tecla ')
            opcion2 = '1'
        case '2': # Visuallización de tareas
            if len(tareas) > 0:
                print('\nLas tareas introducidas, hasta el momento, son las siguientes:\n ')
                for indice, ver in enumerate(tareas):
                    print(f'{indice +1 }.- {ver}')
            else:
                print('\nNo hay tareas introdicidas hasta el momento\n ')

        case '3': # Finalización de tareas de tareas
            print('\n')
            if len(tareas) > 0:
                while opcion2 != '0':
                    for indice, ver in enumerate(tareas):
                        # opción para no ver las completadas (que es lo que se pide)
                        # if tareas[indice][0] == primero_no:
                        #     continue
                        # else:
                            print(f'{indice +1 }.- {ver}')

                    opcion = int(input('\n¿Cual es el número de tarea que quiere completar?\n '))

                    if len(tareas) < opcion: # Control "[" como carácter inicial para control de finalizadas
                        print(f'No existe la ocpión {opcion}')
                    elif tareas[opcion-1][0] == primero_no: # Control de primer 
                        print(f'La opcion {indice + 1 }.- {tareas[opcion-1]} ya está completada')
                    else: # Se modifica la tarea como completada
                        tareas[opcion - 1] = marca + ' ' + tareas[opcion-1]
                    
                    opcion2 = input('\nPulsa "0" si quieres salir,\nen caso contrario cualquier otra tecla ')

                opcion2 = '1'        
            else:
                print('\nNo hay tareas introdicidas hasta el momento\n ')                
        case '4': # Salida
            print('\nHa finalizado la gestíon de tareas\n')
            # break
            control = False

        case _:
            print(f'\nLa opción {opcion} no es correcta.\nPor favor, vuelva a introducir una opción válida')

