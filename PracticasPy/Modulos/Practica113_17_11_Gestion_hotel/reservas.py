import habitaciones as hb
import utils as ut

def nueva_reserva(dichabitaciones,dicreservas):
        
        libre = False
        existe = False
        control = True
        cuantos = 1

        while control:
            print('\nListado habitaciones libres:')
            hb.pinta_dic_habitacion_libre(dichabitaciones)        

            habitacion = input('\nIntroduzca habiración: ').capitalize()
            
            # validar habitaciones
            existe = hb.existe_nombre_hab(habitacion,dichabitaciones)
            libre = hb.valida_hab_libre(habitacion,dichabitaciones)
            #c reación reserva
            if existe == False:
                print('\nLa habitación solicitada no existe en nuestro establecimiento')
            elif libre == False:
                print('\nLa habitación solicitada no está libre')
            else:       
                datos = {}         
                nombre = input('\nIntroduzca el nombre del cliente: ')
                apellido = input('\nIntroduzca el nombre del cliente: ')
                nombre_completo = nombre.strip().capitalize() + ' ' + apellido.strip().capitalize()
        
                desde = input('\nIntrouzca fecha entrada: ')
                hasta = input('\nIntrouzca fecha salida: ')

                lista_k = ['habitacion','desde','hasta','activo']
                lista_v = [habitacion,desde,hasta,'S']

                # ut.guarda_diccio_2('habitacion','desde','hasta',habitacion,desde,hasta,datos)
                ut.guarda_diccio_values(cuantos,datos,lista_k,lista_v)
                ut.guarda_diccio(nombre_completo,datos,dicreservas) 

                #print(dichabitaciones)
                #print (dicreservas)    
                # modificar habitaciones
                hb.reserva_habitacion(habitacion,dichabitaciones,'N',desde,hasta)
                break
            
            salir = input('\n¿Desea seguir haciendo la reserva?\n\tS / N \n')
            if salir.lower() == 'n':
                control = False


def pinta_dic_reservas(dicci):
        """
        Función que saca por consola los valores del diccionario
        Parametros:
            - dicci: diccionario a pintar
        Retorno
            - no tiene retorno pinta el diccionario      
            """
        cont = 0
        for nombre, datos in dicci.items():
                act = datos['activo']

                if act.lower() == 's':
                    cont += 1
                    print(f'{nombre}\tHabitación: {datos['habitacion']}\n\tDesde: {datos['desde']} hasta: {datos['hasta']}')  
        if cont == 0:
              print('\nNo hay reservas activas en este momento')      

def pinta_dic_todas_reservas(dicci):
        """
        Función que saca por consola los valores del diccionario
        Parametros:
            - dicci: diccionario a pintar
        Retorno
            - no tiene retorno pinta el diccionario      
            """
        cont = 0
        for nombre, datos in dicci.items():
                act = datos['activo']
                cont += 1
                print(f'{nombre}\tHabitación: {datos['habitacion']}\n\tDesde: {datos['desde']} hasta: {datos['hasta']}')  

        if cont == 0:
              print('\nNo hay reservas activas en este momento')                 

def pinta_dic_habitacion_libre(dicci):
        """
        Función que saca por consola los valores del diccionario
        Parametros:
            - dicci: diccionario a pintar
        Retorno
            - no tiene retorno pinta el diccionario      
            """
        for nombre, datos in dicci.items():
                lib = datos['libre']
                cont = 0

                entrada = datos['fechaInicio']
                salida = datos['fechaSalida']

                if lib.lower() == 's':
                    libre = 'Si'
                    cont += 1
                    print(f'{nombre}\tLibre: {libre}\n\tDesde: {entrada} hasta: {salida}') 
        if cont == 0:
            print('\nEn este momento no hay habitaciones libres')       

def eliminar_reserva(dicci, clave, valor):
      if clave in dicci:
         dicci.pop(clave)
         print(f"{valor.capitalize()} '{clave}' eliminado correctamente.")
      else:
         print(f"El {valor} '{clave}' no existe en las opciones.")   
         
def modificar_reserva(dicci, clave, valor,valor2):
      if clave in dicci:
        #print(dicci[clave][valor] )
        #print(dicci[clave][valor2] )

        cambio = dicci[clave][valor2].lower()
        print(cambio)
        if cambio == 's':
            dicci[clave][valor2] ='N'
        else:
            dicci[clave][valor2] ='N'

        print(f"{valor.capitalize()} '{clave}' modificado correctamente.")
        #pinta_dic_todas_reservas(dicci)
      else:
         print(f"El {valor} '{clave}' no existe en las opciones.")                     