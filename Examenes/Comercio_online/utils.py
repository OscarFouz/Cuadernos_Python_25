
import csv
import os
from pathlib import Path

def param_archivos(exten,tipo):
        """
        Función que genera diccionario para las aperturas de ficheros 
        Parametros:
            - exten: tipo de fichero que se va a tratar
            - tipo: 'W'- escritura 'R'- lectura
        Retorno
            - diccionario con los parámetros de una apertura de fichero
        """
        codigo = 'utf-8'
        if exten == 'csv':
            return {
                'mode': tipo,
                'newline': '',
                'encoding': codigo
                }
        elif exten == 'txt':
            return {
                'mode': tipo,
                'encoding': codigo
                }  
        elif exten == 'json':
            return {
                'mode': tipo,
                'encoding': codigo
                }   

def carga_ruta(archivo):
    # Obtiene el directorio actual donde se ejecuta el script
    dir_actual = Path(__file__).parent
    # Construye la ruta deseada
    ruta = Path(dir_actual) / 'datos' / archivo
    ruta.parent.mkdir(exist_ok=True)  # crea la carpeta 'datos' si no existe en el raiz
    return ruta


def borra():
        """
        Función que borra pantalla
        Parametros:
            - Sin parámetros
        Retorno
            - Sin retorno
        """        
        if os.name == 'nt':
            os.system('cls')
        else:
            os.system('clear')  

def pinta_menu_lista(titulo,listas = None):
        """
        Función que pinta en consola un menú
        Parametros:
            - título: string con el título del menú
            - lista: opciones de menú que serán pintados en pantalla
        Retorno
            - Sin retorno, hace print directo a consola
        """        
        
        if listas == None:
            listas = []

        print(f'\n\t{titulo}\n')  
        for indice , lista in enumerate(listas):
            print(f'\t{indice + 1}.- {lista} ')
        print('\n')    

def ordena_lista(lista = None):
        """
        Función que ordena una lista alfabéticamente
        Parametros:
            - lista: lista a odenar por defecto vacia
        Retorno
            - retorno, lista1 lista ordenada
        """            
        if lista == None:
            lista = []

        lista1 = sorted(lista) 

        return lista1

def pinta_lista(lista):
        """
        Función que pinta por consola una lista
        Parametros:
            - lista: lista a pintar
        Retorno
            - sin retorno, pinta lista
        """    
        for i, valor in enumerate(lista):
            print(f'{i+1}.- {valor}')        


def pinta_lista_carro_formato(lista):
        """
        Función que pinta por consola la lista carro con formato
        Parametros:
            - lista: lista a pintar
        Retorno
            - sin retorno, pinta lista
        """    
        art_largo = int(max(len(str(fila[1])) for fila in lista)) +3
        # prec_largo = int(max(len(str(fila[2])) for fila in lista)) +3
        # ped_largo = int(max(len(str(fila[3])) for fila in lista)) + 2
        # tot_largo = int(max(len(str(fila[4])) for fila in lista)) + 2

        prec_largo = 15
        ped_largo = 15
        tot_largo = 17

        print('Artículos en el carro')
      
        print(f'{"Id":<5} {"Artículo":<{art_largo}} {"Precio und.":<{prec_largo}} {"Und. Pedido":<{ped_largo}} {"Precio artículo":<{tot_largo}}')
        print('-' * (art_largo + prec_largo + ped_largo + tot_largo + 8))

        # Filas 
        for fila in lista:
            print(f'{fila[0]:<5} {fila[1]:<{art_largo}} {fila[2]:<{prec_largo}} {fila[3]:<{ped_largo}} {fila[4]:<{tot_largo}}')
          

