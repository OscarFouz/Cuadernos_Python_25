import os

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


#def guarda_diccio_2(k1,k2,k3,v1,v2,v3,dicci):
#        """
#        Función que guarda dos posciones de un diccionario 
#        Parametros:
#            - k1..k3: dato de las keys
#            - v1..v3: dato de los valores
#            - dicci: diccionario a cargar
#        Retorno
#            - Sin retorno, hace carga el diccionario
#        """         
#        dicci[k1] = v1
#        dicci[k2] = v2
#        dicci[k3] = v3

def guarda_diccio_values(cuantos,dicci,lista_k,lista_v):
        """
        Función que guarda x posciones de un diccionario 
        Parametros:
            - lista_k: lista k
            - lista_v: valores
            - dicci: diccionario a cargar
        Retorno
            - Sin retorno, carga el diccionario
        """             
        for indice, clave in enumerate(lista_k):  
            dicci[clave] = lista_v[indice]

        # print(dicci)    

def modifica_diccio_value(nombre,dicci,clave,valor):    
        #reservas['Juan Lopez']['activo'] = 'N'
        dicci[nombre][clave] = valor
          

def guarda_diccio(nombre,datos,diccio):
        """
        Función que guarda datos en un diccionario
        Parametros:
            - nombre: dato de la keys
            - datos: diccionario incluido en el diccionario con los datos de los valores
            - diccio: diccionario a cargar
        Retorno
            - no tiene retorno carga el diccionario      
        """
        diccio[nombre] = datos        

def busca_nombre(nombre,diccio):
        """
        Función que busca por key en un diccionario
        Parametros:
            - nombre: dato de la keys
            - diccio: diccionario a consultar
        Retorno
            - no tiene retorno carga el diccionario      
        """      
        if nombre in diccio:
            for clave,valor in diccio[nombre].items():
                print(f'{clave.capitalize()} : {valor}')
        

