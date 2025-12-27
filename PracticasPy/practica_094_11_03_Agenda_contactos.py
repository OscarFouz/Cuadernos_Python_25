'''
3 Agenda de contactos

Crea un programa que gestione una  agenda simple :

* Cada contacto se representará como una tupla `(nombre, teléfono)`.
* Los contactos se guardarán en una  lista .
* Implementa funciones para:
  * Añadir un nuevo contacto.
  * Buscar un contacto por nombre.
  * Mostrar todos los contactos ordenados alfabéticamente.
  * Eliminar un contacto por nombre.

'''

def incluye_contacto(lista = None):
        nombre = input('\nIntroduzca el nombre: ')
        tel = input('\nIntroduzca el teléfono: ')

        contacto = (nombre,tel)

        lista.append(contacto)
        return lista
    
def busca_contacto(valor,lista = None):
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

def elimina_contacto(valor,lista = None):
        if lista == None:
          lista = []
        
        
        encontrados = [a for a in lista if a[0].lower() == valor.lower()]
        if encontrados:
            for e in encontrados:
              print(f'Se procede a eliminar el siguiente contacto : {e}')
              contactos.remove(e)
            
            pinta_lista(contactos)
                      

control = True
contactos = []


while control:
# Introducción del menú
    print('''\Agenda
          1. Agregar contacto
          2. Busqueda por nombre
          3. Mostrar contactos ordenados
          4. Eliminar contacto por nombre
          5. Salir

          ''')    
    
    opcion = input('\nIntroduzca la opción deseada: ')

    match opcion:
        case '1':
            incluye_contacto(contactos)
            print(contactos)
        case '2':
            nombre = input('Introduce el nombre a buscar: ')
            busca_contacto(nombre,contactos)
        case '3':
            lista_ordenada = ordena_lista(contactos)
            print(f' La lista ordenada alfabeticamente es:')
            pinta_lista(lista_ordenada)
            # for i, alfabe in enumerate(lista_ordenada):
            #      print(f'{i+1} {alfabe}')
        case '4':
            pinta_lista(contactos)
            nombre = input('Introduce el nombre a ELIMINAR: ')
            elimina_contacto(nombre,contactos)
        case '5':
            print('Ha decidido salir')
            control = False
        case _:
            print(f'La "{opcion}" no está contemplada en el menú')