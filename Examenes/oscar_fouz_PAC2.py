# Limpieza consola

import random
import os

if os.name == 'nt':
    os.system('cls')
else:
    os.system('clear')

control = True
control_tipo = True
seguro = "N"
entrantes = []
principales = []
postres = []
menus = []
mensa = 'Introduzca el plato: '



while control:
# Introducción del menú
    print('''\nOpciones
          1. Agregar plato
          2. Listar platos
          3. Generar menú
          4. Listar menús
          5. Borrar menú generado
          6. Salir

          ''')    
    
    opcion = input('\nIntroduzca la opción deseada: ')

    match opcion:
        case '1': # Introducción de platos

            while control_tipo: # Selección del tipo de plato a introducir
                print('''\nTipo de plato
                        1. Entrante
                        2. Principal
                        3. Postre
                        4. Salir
                    ''')
                
                opcion_menu = input('\nIntroduzca el tipo de plato: ')

                match opcion_menu:
                    case '1': # Introducción platos entrantes 
                        plato = input(f'{mensa} entrante: ')
                        entrantes.append(plato)
                    case '2':# Introducción platos principales
                        plato = input(f'{mensa} principal: ')
                        principales.append(plato)
                    case '3': # Introducción platos postres
                        plato = input(f'{mensa} postre: ')
                        postres.append(plato)
                    case '4':# Salida del menú de introcucción de platos
                        control_tipo = False
                        print('\nHa concluido la entrada de platos')
                    case _: # Validación de opción introducida
                        print(f'\nLa opción elegidad, "{opcion_menu}", no está dentro del rango solicitado')
            
            control_tipo = True

        case '2': # Listado de platos posibles para el menú organizados por tipo 
            print ('\nLos posibles platos integrantes del menú son: ')

            print (f'\nEntrantes:')
            if len(entrantes) > 0: # Validación de entrada de plato
                for indice, entrante in enumerate(entrantes):
                    print(f'\t{indice +1 }.- {entrante}')
            else:
                print('\nNo se ha intoducido ningún entrante')

            print (f'\nPrincipales:')
            if len(principales) > 0: # Validación de entrada de plato
                for indice, principal in enumerate(principales):
                    print(f'\t{indice +1 }.- {principal}')
            else:
                print('\nNo se ha intoducido ningún principal')                

            print (f'\nPostres:')                
            if len(postres) > 0: # Validación de entrada de plato
                for indice, postre in enumerate(postres):
                    print(f'\t{indice +1 }.- {postre}')      
            else:
                print('\nNo se ha intoducido ningún postre')            

        case '3': # Generación aleatoria de menús a partir de las listas (Se guardan en tupla)
            if len(entrantes) > 0 and len(principales) > 0 and len(postres) > 0: # Validación mínimo de tipos de plato
                ran_entra = random.randint(0,len(entrantes)-1)
                ran_princi = random.randint(0,len(principales)-1)
                ran_post = random.randint(0,len(postres)-1)
        
                menu = (entrantes[ran_entra],principales[ran_princi],postres[ran_post])
                print(f'Se ha generado el siguiente Menú: \nEntrante - {menu[0]}, Principal - {menu[1]}, Postre - {menu[2]}')

                menus.append(menu)
            else:
                print('\nDebe haber como mínimo 1 plato de cada tipo para poder realizar un menú')
            
        case '4': # Listado de menús (Lista de tuplas)
            if len(menus) > 0: # Validación de existencia de valores en la tupla de menús
                print('\nLos menús introducidos son: ')
                for indice, menu in enumerate(menus):
                    print(f'\t{indice +1 }.- Menú: Entrante - {menu[0]}, Principal - {menu[1]}, Postre - {menu[2]}')
            else:
                print('\nNo hay ningún menú generado')
        case '5':
            try:
                if len(menus) > 0: #control de elementos en lista
                    for indice, menu in enumerate(menus):
                        print(f'\t{indice +1 }.- Menú: Entrante - {menu[0]}, Principal - {menu[1]}, Postre - {menu[2]}')

                    men_del = int(input('\nIntroduzca el número del menú a eliminar: '))

                    if men_del > 0 and men_del <= indice -1 : # validación de petición correcta de eliminación
                        seguro = input(f'\n¿Está seguro de eliminar el menu {menus[men_del - 1]}?\npulse "S" para borrar, cualquier otra tecla para cancelar ').upper()
                        print(f'seguro {seguro}')
                        # seguro = input(f'|n¿Está seguro de eliminar el menú ?\npulse "S" para borrar, cualquier otra tecla para cancelar ').upper
                        
                        if seguro.upper() == 'S': # Validación de decisión en borrado
                            print (f'\nSe procede a eliminar el menú {menus[men_del - 1]}')
                            del menus[men_del - 1] # borrado de elemento
                            # menus.remove(menus[men_del - 1])
                        else:
                            print('\nNo se ha borrado ningún menú')
                    else:
                        print(f'\nEl número de menú introducido {men_del}, no está incluido en la lista')
                else:
                    print('No existe ningún menú para borrar')
            except ValueError:
                    print(f'\nLa opción introducida es erronea, debe ser un valor numérico')
                

        case '6': # Salida menú principal
            control = False
            print('\nHa finalizado la gestión de menús')
        case _:# Validación de opción introducida
            print(f'\nLa opción elegidad, "{opcion}", no está dentro del rango solicitado')