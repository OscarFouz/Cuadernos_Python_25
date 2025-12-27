'''
Módulo de funciones
'''
# imports
import os
import random


####################  SISTEMA  -----------------------------------------------------------------
# Limpieza consola
def borra():
        if os.name == 'nt':
            os.system('cls')
        else:
            os.system('clear')

####################  ESPECÍFICOS  -----------------------------------------------------------------

def pinta_menu():
        print('''\n\tOpciones\n
            1 Ver destinos disponibles
            2 Añadir nuevo destino
            3 Eliminar destino
            4 Crear itinerario de viaje
            5 Salir

            ''')  
        
def pinta_espacios_entre_distancias(lon1,lon2):  
        distancia = lon2 - lon1
        blancos = ''
        for i in range(0,distancia):
            blancos = blancos + ' '
        return blancos

####################  DICCIONARIOS  -----------------------------------------------------------------        
        
def carga_inicial_diccio_diccio(diccio):
        datos = {}
            # destinos = {
            #       'Puerto Principe':{'Km':5412,'precio':3302},
            #       'Tokio':{'Km':8541,'precio':7147},
            #       'Alcantarilla':{'Km':621,'precio':201},
            #       'Londres':{'Km':2588,'precio':1200}
            #       }      
        guarda_diccio_2_valores('Km','precio',5412,3302,datos)
        guarda_diccio_nmbre_diccio( 'Puerto Principe',datos, diccio)

        guarda_diccio_2_valores('Km','precio',8541,7147,datos)
        guarda_diccio_nmbre_diccio( 'Tokio',datos, diccio)

        guarda_diccio_2_valores('Km','precio',621,201,datos)
        guarda_diccio_nmbre_diccio( 'Alcantarilla',datos, diccio)

        guarda_diccio_2_valores('Km','precio',2588,1200,datos)
        guarda_diccio_nmbre_diccio( 'Londres',datos, diccio)

        guarda_diccio_2_valores('Km','precio',3456,3654,datos)
        guarda_diccio_nmbre_diccio( 'New York',datos, diccio)

        guarda_diccio_2_valores('Km','precio',3445,1234,datos)
        guarda_diccio_nmbre_diccio( 'Jalisco',datos, diccio)

        guarda_diccio_2_valores('Km','precio',5678,2345,datos)
        guarda_diccio_nmbre_diccio( 'Nairobi',datos, diccio)

        guarda_diccio_2_valores('Km','precio',3265,2009,datos)
        guarda_diccio_nmbre_diccio( 'Sidney',datos, diccio)            

        return diccio

def pinta_dic_viajes(dicci):
        largo =  len((max(dicci.keys(), key=len)))

        for nombre, datos in dicci.items():
            blancos = pinta_espacios_entre_distancias(len(nombre),largo)
            km = datos['Km']
            precio = datos['precio']
            print(f"{nombre}:{blancos} {km} Kilómetros --> {precio} Euros")

            # print( max(dicci.keys(), key=len) )


def presenta_viaje(lista,diccio):
        KM_tot = 0
        Precio_tot = 0
        for nombre in lista:
            KM_tot += diccio[nombre]['Km']
            Precio_tot += diccio[nombre]['precio']
# llamada 
#      nombre = input('\nEscriba el nombre del destino: ')
#      kilometros = int(input(f'\nEscriba los kilometros hasta  {nombre}: '))
#      precio = int(input(f'\nEscriba el precio del viaja a {nombre}: '))
#      guarda_diccio_2_valores('Km','precio',kilometros,precio,datos) 
#      guarda_diccio_nmbre_diccio(nombre,datos,destinos)

# sin acabar
# def carga_diccio_diccio(diccio,num_values,lista_keys,lista_values):
        
#         datos = guarda_valores_diccio(num_values,lista_values,diccio)
#         guarda_keys_values_diccio(lista_keys,datos)


# def guarda_valores_diccio(num_values,lista_values):
#         valores = {}
#         for indice , lista in enumerate(lista_values):
#             valores[indice] = lista

#         return valores
        

# def guarda_keys_values_diccio(lista_keys,datos,diccio):
#         for indice , lista in enumerate(lista_keys):
#             diccio[lista] = datos

def busca_max_key_diccio_lon(dicci):
        largo =  len((max(dicci.keys(), key=len)))
        return largo

def busca_max_key_diccio_def(dicci):
        definicion =  (max(dicci.keys(), key=len))
        return definicion

def busca_min_key_diccio_lon(dicci):
        largo =  len((min(dicci.keys(), key=len)))
        return largo

def busca_min_key_diccio_def(dicci):
        definicion =  (min(dicci.keys(), key=len))
        return definicion

def guarda_diccio_2_valores(k1,k2,v1,v2, dicci) :
        dicci[k1] = v1
        dicci[k2] = v2

def guarda_diccio_nmbre_diccio(nombre,datos , diccio):
        diccio[nombre] = datos
         
def busca_nombre_diccio(nombre,diccio):
        if nombre in diccio:
            for clave,valor in diccio[nombre].items():
                print(f'{clave.capitalize()} : {valor}')
            
def eliminar_nombre_diccio(diccio, nombre, descripcion):
        if nombre in diccio:
            diccio.pop(nombre)
            print(f"{descripcion.capitalize()} '{nombre}' eliminado correctamente.")
        else:
            print(f"El {descripcion} '{nombre}' no existe en las opciones.")         

def busca_valores_diccio(nombre,diccio):  
        valor = diccio[nombre] 
        print(valor)

        return valor



        return KM_tot, Precio_tot 

# def pinta_dic2(diccio,datos):
#         for nombre,datos in diccio.items():
#             print(f'{nombre.capitalize()} --> {datos}')                     


####################  LISTAS  -----------------------------------------------------------------

def pinta_menu_lista(listas,):
        print('\n\titulo\n')  
        for indice , lista in enumerate(listas):
              print(f'\t{indice + 1}.- {lista} ')
        print('\n')


''' FALTA HACERLAS GENÉRICAS '''
def guarda_valor_lista(lista = None):
        nombre = input('\nIntroduzca el nombre: ')
        tel = input('\nIntroduzca el teléfono: ')

        contacto = (nombre,tel)

        lista.append(contacto)
        return lista

def busca_valor_lista(valor,lista = None):
        if lista == None:
                lista = []

        encontrados = [a for a in lista if a[0].lower() == valor.lower()]
        if encontrados:
                for e in encontrados:
                        print(f'El contacto buscado es: {e}')


def ordena_lista(lista = None):
        if lista == None:
        lista = []
        suma = 0
        
        lista1 = sorted(lista)
        
        return lista1

def pinta_lista(lista):
      for i, valor in enumerate(lista):
          print(f'{i+1}.- {valor}')     

def elimina_valor_lista(valor,lista = None):
        if lista == None:
          lista = []
        
        encontrados = [a for a in lista if a[0].lower() == valor.lower()]
        if encontrados:
            for e in encontrados:
              print(f'Se procede a eliminar el siguiente contacto : {e}')
              lista.remove(e)
            
            pinta_lista(lista)

def pinta_lista(lista):
        for i, valor in enumerate(lista):
            print(f'{i+1}.- {valor}')           


def calculo_textos_lista(texto):
        vocal = 'aeiouáéíóú'
        work_lista = []
        cont_car = 0
        larga = 0
        cont_voc = 0
        cont_pal = 0

        print(f'texto {texto}')

        for i in texto:
            if i.lower() in vocal:
                cont_voc += 1  
            
            if i.lower() !='':
                cont_car += 1

        work_lista = texto.split()
        cont_pal = len(work_lista)
        larga = max(work_lista, key=len)
        lista = [cont_car,cont_pal,cont_voc,larga]
        return lista

####################  TUPLAS  -----------------------------------------------------------------
def elimina_dupli_tupla(tupli):
        conju = set(tupli)
        conju2 = tuple(set(tupli))
        tupli_no_dobles = tuple(conju)
        return tupli_no_dobles

def busca_posicion_tupla(tupli,valor):
        posicion = tupli.index(valor)
        return posicion
####################  CONJUNTOS  -----------------------------------------------------------------        



####################  llamadas  -----------------------------------------------------------------

lista = ['entrada','modificación','salida','borra']

pinta_menu_lista(lista)