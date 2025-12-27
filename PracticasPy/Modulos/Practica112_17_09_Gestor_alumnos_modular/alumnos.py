import os

def borra():
        if os.name == 'nt':
            os.system('cls')
        else:
            os.system('clear')  

def pinta_menu_lista(listas,titulo):
        print(f'\n\t{titulo}\n')  
        for indice , lista in enumerate(listas):
            print(f'\t{indice + 1}.- {lista} ')
        print('\n')            

def agregar_alumno(nombre,lista = None):
        if lista == None:
                lista = []

        lista.append(nombre)

def mostrar_alumnos(lista):
        if len(lista) > 0: # Se puede poner if not alumnos: en ese caso el código va al else
            print('\nAlumnos de clase :\n ')
            for indice, ver in enumerate(lista):
                print(f'{indice +1 }.- {ver}')
        else:
            print('\nNo tenemos alumnos por el momento\n ')

def buscar_alumno(nombre,lista = None):
        if lista == None:
            lista = []

        encontrados = []
        
        encontrados = [a for a in lista if a.lower() == nombre.lower()]
        # for a in lista:
        #     print(f'en lista indice = {a}')
        #     if a.lower() == nombre.lower(): 
        #         encontrados.append(nombre)
        #         print(nombre)

        if encontrados:
            print('\nSe han encontrado las siguientes coincidencias: \n')
            for e in encontrados:
                print(f'{e}')