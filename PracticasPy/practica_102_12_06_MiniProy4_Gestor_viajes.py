'''
Miniproyecto: Gestor de viajes

Objetivo general

Crear un programa que permita gestionar un catálogo de destinos turísticos y planificar un viaje, calculando costes, distancias y tiempos estimados de recorrido.
El usuario podrá añadir destinos, listar los disponibles, crear su itinerario y obtener un resumen final del viaje.

Contenidos que se aplican

* Variables y tipos de datos (`str`, `int`, `float`, `bool`)
* Condicionales (`if`, `elif`, `else`)
* Bucles (`while`, `for`)
* Estructuras de datos (listas y diccionarios)
* Funciones (definición, parámetros, retorno)
* Validación de entradas
* Operaciones aritméticas y con strings


Enunciado

Diseña un Gestor de Viajes con las siguientes funcionalidades:

1. Catálogo de destinos
   * El programa arranca con una lista inicial de destinos (nombre, distancia en km y precio del billete).
   * El usuario puede añadir nuevos destinos o eliminarlos si lo desea.


2. Planificación del viaje
   * El usuario puede seleccionar varios destinos para construir su itinerario.
   * No se pueden repetir destinos en el mismo viaje.

3. Cálculos automáticos
   * Al finalizar la selección, el programa muestra:
     * Total de destinos seleccionados
     * Distancia total recorrida
     * Coste total del viaje
     * Duración estimada (suponiendo 100 km/h de media)
   * Si el total supera 2000 km, el programa ofrecerá un descuento del 10% en el coste final.

4. Menú principal interactivo
   * 1 Ver destinos disponibles
   * 2 Añadir nuevo destino
   * 3 Eliminar destino
   * 4 Crear itinerario de viaje
   * 5 Salir

5. Salida final esperada
   * Mensaje con el resumen del viaje (nombre de destinos, distancia total, precio final, duración estimada).
'''
# Limpieza consola
import os

# funciones
def borra():
   if os.name == 'nt':
      os.system('cls')
   else:
      os.system('clear')

def pinta_menu():
      print('''\n\tOpciones\n
         1 Ver destinos disponibles
         2 Añadir nuevo destino
         3 Eliminar destino
         4 Crear itinerario de viaje
         5 Salir

         ''')  
         
def carga_inicial(destinos):
      datos = {}
         # destinos = {
         #       'Puerto Principe':{'Km':5412,'precio':3302},
         #       'Tokio':{'Km':8541,'precio':7147},
         #       'Alcantarilla':{'Km':621,'precio':201},
         #       'Londres':{'Km':2588,'precio':1200}
         #       }      
      guarda_diccio_2('Km','precio',5412,3302,datos)
      guarda_diccio( 'Puerto Principe',datos, destinos)

      guarda_diccio_2('Km','precio',8541,7147,datos)
      guarda_diccio( 'Tokio',datos, destinos)

      guarda_diccio_2('Km','precio',621,201,datos)
      guarda_diccio( 'Alcantarilla',datos, destinos)

      guarda_diccio_2('Km','precio',2588,1200,datos)
      guarda_diccio( 'Londres',datos, destinos)

      guarda_diccio_2('Km','precio',3456,3654,datos)
      guarda_diccio( 'New York',datos, destinos)

      guarda_diccio_2('Km','precio',3445,1234,datos)
      guarda_diccio( 'Jalisco',datos, destinos)

      guarda_diccio_2('Km','precio',5678,2345,datos)
      guarda_diccio( 'Nairobi',datos, destinos)

      guarda_diccio_2('Km','precio',3265,2009,datos)
      guarda_diccio( 'Sidney',datos, destinos)            

      return destinos

def guarda_diccio_2(k1,k2,v1,v2, dicci) :
      dicci[k1] = v1
      dicci[k2] = v2

def guarda_diccio(nombre,datos , destinos):
      destinos[nombre] = datos

def pinta_espacios_entre_distancias(lon1,lon2):  
      distancia = lon2 - lon1
      blancos = ''
      for i in range(0,distancia):
         blancos = blancos + ' '
      return blancos
      
def busca_max_key_diccio(dicci):
      largo =  len((max(dicci.keys(), key=len)))
      return largo

#
def pinta_dic(dicci):
      # largo =  len((max(dicci.keys(), key=len)))
      largo = busca_max_key_diccio(dicci)

      for nombre, datos in dicci.items():
         blancos = pinta_espacios_entre_distancias(len(nombre),largo)
         km = datos['Km']
         precio = datos['precio']
         print(f"{nombre}:{blancos} {km} Kilómetros --> {precio} Euros")

         # print( max(dicci.keys(), key=len) )
         
         
def busca_nombre(nombre,diccio):
      if nombre in diccio:
         for clave,valor in diccio[nombre].items():
            print(f'{clave.capitalize()} : {valor}')
            
         
def eliminar_nombre(destinos, nombre, descripcion):
      if nombre in destinos:
         destinos.pop(nombre)
         print(f"{descripcion.capitalize()} '{nombre}' eliminado correctamente.")
      else:
         print(f"El {descripcion} '{nombre}' no existe en las opciones.")         

def busca_valores(nombre,diccio):  
      valor = diccio[nombre] 
      print(valor)

      return valor

def presenta_viaje(lista,diccio):
      KM_tot = 0
      Precio_tot = 0
      for nombre in lista:
         KM_tot += diccio[nombre]['Km']
         Precio_tot += diccio[nombre]['precio']

      # solución Manu, falta adaptarla, aquí no funciona bien
      # KM_tot1 = sum(diccio[d].get('Km',0) for d in diccio)
      # Precio_tot1 = sum(diccio[d].get('precio',0) for d in diccio)
      # print(f'KM_tot1 {KM_tot1} Precio_tot1 {Precio_tot1} ')

      return KM_tot, Precio_tot 


# def pinta_dic2()
#       for nombre,datos in destinos.items():
#          print(f'{nombre.capitalize()} --> {datos}')                     

def pinta_lista(lista):
      for i, valor in enumerate(lista):
         print(f'{i+1}.- {valor}')    


# def variables
destinos = {}
datos = {}
planificador = []
control = True


# main

carga_inicial(destinos)
# print(destinos)

while control:
  
   pinta_menu()
   opcion = input('\nIntroduzca la opción deseada ') 
   borra()

   match opcion:
      case '1': # Ver destinos disponibles
         # print(f'destinos 2 {destinos}')
         pinta_dic(destinos)
               
      case '2': # Añadir nuevo destino
         try:
            nombre = input('\nEscriba el nombre del destino: ')
            kilometros = int(input(f'\nEscriba los kilometros hasta  {nombre}: '))
            precio = int(input(f'\nEscriba el precio del viaja a {nombre}: '))

            # guarda_diccio_2('Km','precio',2588,1200,datos)
            guarda_diccio_2('Km','precio',kilometros,precio,datos) 
            guarda_diccio(nombre,datos,destinos)

         except ValueError:
            print(f'\nLa opción introducida es erronea, debe ser un valor numérico')
         # print(f'\ndestinos introducidos {destinos}')         
      case '3': # Eliminar destino
         pinta_dic('\n')
         pinta_dic(destinos)
         nombre = input('\nIntroduce el destino a borrar: ')
         eliminar_nombre(destinos, nombre,  'destino')
         
      case '4': # Crear itinerario de viaje
         try:
            cuantos = int(input('\n¿Cuantos destinos desea visitar? '))
            cont = 0
            
            while cont < cuantos:
               destino = input('\nintroduzca destino a visitar: ')
               if destino in destino and destino not in planificador:
                  planificador.append(destino)
                  cont += 1
               elif destino in planificador:
                  print(f'\nEl destino introducido {destino} ya está incluido en la planificación')
               else:
                  print(f'\nEl destino introducido {destino} no está en el catálogo')

         except ValueError:
            print(f'\nLa opción introducida es erronea, debe ser un valor numérico')

         # print (f'planificador {planificador}')
         # print (f'destinos {destinos}')
         presenta_viaje(planificador,destinos)
         km, precio = presenta_viaje(planificador,destinos)

         print('\nPlan de viaje\n')
         pinta_lista(planificador)
         print(f'\n\tCon una distancia de {km} kilómetros recorridos')
         print(f'\n\tCon un tiempo de {km / 100} horas de viaje')

         if km > 2000:
            print(f'\n\tCon un precio inicial de  {precio} Euros')
            print(f'\n\tCon un precio final de {precio - ((precio * 10)/100)} con un descuento de {(precio * 10)/100} Euros al aplicar el 10% de descuento por mas de 2000 Km\n')
         else:
            print(f'\n\tCon un precio de {precio} horas')
         
         # print(planificador)
      case '5':
         control = False
         print('\nHa salido de aplicación')
      case _:
         print (f'\nLa opción introducida {opcion} no está incluida')

   # borra()





