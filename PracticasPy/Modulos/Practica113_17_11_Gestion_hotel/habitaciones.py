import utils as ut

def carga_habitaciones(num,dicci):
        """
        Función carga una lista con las habitaciones totales del hotes
        Parametros:
            - num: numero de habitaciones que tendrá el hotel
            - lista: linta con el nombre de las habitaciones tipo "Habitación 1"
        Retorno
            - Sin retorno, hace carga de lista
        """             
        # print(f'num {num} dicci {dicci}')
        #datos = {}
        desc = 'H.'

        for i in range(0,num):
            habitacion = (desc + str(i+1)) 
            lista_k = ['libre','fechaInicio','fechaSalida']
            lista_v = ['S','','']
            cuantos = 3
            datos = {}
            #ut.guarda_diccio_2('libre','fechaInicio','fechaSalida','S','','',datos)
            ut.guarda_diccio_values(cuantos,datos,lista_k,lista_v)
            ut.guarda_diccio(habitacion,datos,dicci)


def pinta_dic_habitacion(dicci):
        """
        Función que saca por consola los valores del diccionario
        Parametros:
            - dicci: diccionario a pintar
        Retorno
            - no tiene retorno pinta el diccionario      
            """
        for nombre, datos in dicci.items():
                lib = datos['libre']

                if lib.lower() == 's':
                    libre = 'Si'
                else:
                    libre = 'No' 
                entrada = datos['fechaInicio']
                salida = datos['fechaSalida']


                print(f'{nombre}\tLibre: {libre}\n\tDesde: {entrada} hasta: {salida}')        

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

def valida_hab_libre(nombre,diccio):
        """
        Función que busca por key en un diccionario y valida si el valor libre.lower() = 's'
        Parametros:
            - nombre: dato de la keys
            - diccio: diccionario a consultar
        Retorno
            - True si valor = 's' o False en caso contrario   
        """      
        if nombre in diccio:
            libre = False

            for clave,valor in diccio[nombre].items():  
                if clave == 'libre':
                    # print(f'for clave: {clave} valor {valor}')  
                    if str(valor).lower() == 's':
                        libre = True
            return libre
                

def existe_nombre_hab(nombre,diccio):
        """
        Función que busca por key en un diccionario si existe una habitación
        Parametros:
            - nombre: dato de la keys
            - diccio: diccionario a consultar
        Retorno
            - True si existe y False en caso contrario      
        """     
        existe = False
        if nombre in diccio:
            existe = True
        
        return existe



def reserva_habitacion(habitacion,diccio,libre,desde,hasta):
        """
        Función que modifica el diccionario incluyendo los nuevos datos de la reserva
        Parametros:
            - habitacion key del diccionario
            - diccio: diccionario
            - libre: S -habitación libre, N - ocupada
            - desde: fecha desde reserva
            - hasta: fecha hasta reserva
            
        Retorno
            - Sin retorno modifica el diccionario  
        """           
        print(diccio[habitacion])
        diccio[habitacion]['libre'] = libre
        diccio[habitacion]['fechaInicio'] = desde
        diccio[habitacion]['fechaSalida'] = hasta



