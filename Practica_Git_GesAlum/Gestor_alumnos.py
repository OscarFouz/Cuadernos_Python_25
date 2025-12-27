''' Pràctica 11. Miniprojecte III
    Gestor de Alumnos con Menú

Objetivo
Crear un programa en Python que permita gestionar información de alumnos utilizando:

* Listas y tuplas para almacenar los datos.
* Bucles y condicionales para controlar el flujo del programa.
* Operaciones con números y strings para cálculos y validaciones

Requisitos del programa
El programa debe incluir un menú interactivo con las siguientes opciones:

1. Agregar alumno
     * Solicitar al usuario los datos del alumno:
     * Nombre (string)
     * Edad (entero)
     * Nota final (decimal entre 0 y 10)
   * Validar que la nota esté entre 0 y 10.
   * Guardar los datos como una tupla (nombre, edad, nota) dentro de una  lista de alumnos .


2. Mostrar todos los alumnos
   * Imprimir la lista completa de alumnos con todos sus datos.

3. Mostrar alumnos aprobados
   * Mostrar solo los alumnos cuya nota final sea mayor o igual a 5.

4. Mostrar estadísticas de la clase
   * Calcular y mostrar la nota media de todos los alumnos.
   * Mostrar la nota más alta y la nota más baja de la clase.

5. Buscar alumno por nombre
   * Permitir al usuario introducir un nombre y buscar si existe en la lista.
   * Mostrar los datos del alumno si se encuentra, o un mensaje si no existe.

6. Salir
   * Finalizar la ejecución del programa.

---

Indicaciones adicionales

* El menú debe repetirse hasta que el usuario elija la opción  Salir.
* Utilizar bucles y condicionales para controlar la interacción del menú y la validación de datos.
* Cada alumno se debe almacenar como una tupla y todos los alumnos se deben guardar en una lista .
* Se deben usar operaciones con números para calcular la media y determinar la nota más alta y más baja.
* Se deben utilizar operaciones con strings para permitir búsquedas de nombres sin importar mayúsculas o minúsculas.
* El programa debe ser claro y legible , mostrando mensajes descriptivos para el usuario.


'''
# Limpieza consola
import time
import os
if os.name == 'nt':
    os.system('cls')
else:
    os.system('clear')

# Definición variables
alumnos = []
control = True
# ver_nota = True
# edad_num = True
# nota_num = True
opcion2 = 1
cuantos = 0
media = 0
suma = 0


while control:
# Introducción del menú
    print('''\nOpciones
          1. Agregar Alumno
          2. Mostrar todos los alumnos
          3. Mostrar alumnos aprobados
          4. Mostrar estadísticas de la clase
          5. Buscar alumno por nombre
          6. Salir

          ''')    
    
    opcion = input('\nIntroduzca la opción deseada: ')
    

    match opcion:
        case '1': # Agregar alumno
            while opcion2 != '0': # Control para poder insertar más de un alumno sin pasar por menú principal
                # Inicializo variable de control
                ver_nota = True
                edad_num = True
                nota_num = True
                #Entrada de datos
                while True:
                    nombre = input('\nIntroduzca el nombre del alumno: ').strip()
                    if nombre:
                        break
                    else:
                        print('El nombre no puede estar vacio')
    
                while True:        
                    apellido = input('\nIntroduzca el apellido del alumno: ')
                    if apellido:
                        break
                    else:
                        print('El apellido no puede estar vacio')     
                                   
                while edad_num == True: #Control de entrada de edad numérica
                    try:
                        edad = int(input('\nIntroduzca la edad del alumno: '))
                        edad_num = False
                    except ValueError:
                        print(f'\nLa edad introducida es erronea, debe ser un valor numérico')
                        edad_num = True                    
                    
                while nota_num == True: #Control de entrada de nota numérica
                    try:
                        while ver_nota == True: #Control de nota entre 0 y 10
                            nota = int(input('\nIntroduzca la nota final del alumno: '))
                            if nota >=0 and nota <=10:
                                ver_nota = False
                                nota_num = False
                            else: 
                                print(f'\nLa nota introducida {str(nota)} es erronea, debe estar comprendida entre 0 y 10')
                                # ver_nota = True
                        ver_nota = True
                        
                    except ValueError:
                        print(f'\nLa nota introducida es erronea, debe ser un valor numérico')
                        nota_num = True   
                        
                alumno = (nombre,apellido,edad,nota)
                alumnos.append(alumno)
                # opción de volver a introducir sin salir a menú principal
                opcion2 = input('\nPulsa "0" si quieres salir,\nen caso contrario, cualquier otra tecla ')          
            opcion2 = '1'
        case '2': # Mostrar todos los alumnos
            if len(alumnos) > 0: # Se puede poner if not alumnos: en ese caso el código va al else
                print('\nAlumnos de clase :\n ')
                for indice, ver in enumerate(alumnos):
                    print(f'{indice +1 }.- {ver}')
            else:
                print('\nNo tenemos alumnos por el momento\n ')

        case '3': # Mostrar alumnos aprobados
            print('\nAlumnos de clase aprobados\n')
            if len(alumnos) > 0:
                for indice, ver in enumerate(alumnos):
                    if alumnos[indice][3] >= 5:
                        print(f'{indice +1 }.- {ver}')
                        cuantos += 1
                if cuantos == 0:
                    print(f'\nDe los {len(alumnos)} inscritos, no hay ningún alumno aprobado\n ')    
            else:
                print('\nNo hay ningún alumno aprobado hasta el momento\n ')    
            
        case '4': # Mostrar estadísticas de la clase
            if not alumnos:
                print('No hay alumnos')
            else:
                notas = [a[3] for a in alumnos]
                print(notas)
                print(sum(notas))
                media = sum(notas) / len(notas)
                print('Estadisticas')
                print(f'La media es {media}')
                print(f'La no ta máxima es {max[notas]}')
                print(f'La no ta mínima es {min[notas]}')

                
            # if len(alumnos) > 0:     
            #     for indice, ver in enumerate(alumnos):
            #         suma = suma + alumnos[indice][3]
            #     cuantos = len(alumnos)
            #     media = suma / cuantos
            #     print(f'\nLa nota media de la clase es {round(2,media)}')
            #     cuantos = 0
            #     media = 0
            #     suma = 0
            # else:
            #     print('\nNo hay ningún alumno introducido\n ')  
        case '5': # Buscar alumno por nombre
            if len(alumnos) > 0: 
                buscado = input('\nIntroduce el nombre del alumno a buscar ')
                conta = 0

                encontrados = [a for a in alumnos if a[0].lower() == buscado.lower()]
                if encontrados:
                    for e in encontrados:
                        print(e)

                for indice, ver in enumerate(alumnos):
                    if alumnos[indice][0] == buscado:
                        print(f' El alumno buscado es:')
                        print(f'Nombre:    {alumnos[indice][0]}')
                        print(f'Apellido:  {alumnos[indice][1]}')
                        print(f'Edad:      {alumnos[indice][2]} años')
                        print(f'Nota:      {alumnos[indice][3]}')

                        conta += 1
                        print(f'buscado {buscado}')
                        print(f'el indice es: {alumnos[indice].index(buscado)}')
                        print(f'La posición es: {alumnos[indice][0].index(buscado)}')
                        break
                if conta ==  0:
                    print(f'\nNo se ha encontrado ningún alumno de nombre {buscado}')

                conta = 0
            else:
                print('\nNo se pueden buscar alumnos ya que no hay ningún alumno introducido\n ')  
        case '6': # Salida
            time.sleep(2)
            print('\nHa finalizado la gestíon de alumnos\n')
            control = False

        case _:
            print(f'\nLa opción {opcion} no es correcta.\nPor favor, vuelva a introducir una opción válida')

