import utils as ut
import stock as st

def pedido_nuevo(li_carro,di_strock):
        """
        Función que tiene la lógica de la venta
        Parametros:
            - li_carro: lista de listas con los articulos ya pedidos
            - di_strock: diccionario con todos los articulos en  stock 
        Retorno
            - retorno, cli_carro
        """          
        exites = False
        compra = []
        prod_id = input('\nMarque la "id" del producto elegido: ') 
        compra = st.busca_id_diccio(prod_id,di_strock)
        lista_k = ['id','producto','precio_ud','cantidad','tot_art']
        cantidad = 0
        lista_tmp = []

        if compra == None: # validación de existencia de producto
            print(f'\nNo existe el producto con id {prod_id}')
        elif compra[3] == '0': # validación de stock de producto
            print(f'\nLo sentimos, no quedan existencias de  {compra[1]}')
        else:
            articulo_exis = valida_articulo_ya_pedido(li_carro, prod_id) #busca si ya se ha pedido ese articulo
            if articulo_exis:
                print(f'\nEl artículo {articulo_exis[1]} con id {articulo_exis[0]} ya se ha pedido con {articulo_exis[3]} unidades.')
                cambio = input(f'\n¿Desea modificarlo? (Marque "S" para modificar): ')
                
                if cambio.lower() == 's':
                    lista_tmp = venta_efectiva(compra, li_carro) 
                    if lista_tmp != None:
                        li_carro = borra_carro(li_carro,articulo_exis)
                        li_carro.append(lista_tmp)
                        cantidad = int(lista_tmp[3])
                        st.actualizar_stock(di_strock, prod_id, cantidad)

            else:
                lista_tmp = venta_efectiva(compra, li_carro)
                if lista_tmp != None:
                    li_carro.append(lista_tmp)
                    cantidad = int(lista_tmp[3])
                    st.actualizar_stock(di_strock, prod_id, cantidad)

        return li_carro
            

def venta_efectiva(compra,li_carro):        
        """
        Función que valida los stock antesd de la venta y en caso de 
                ser correcta genera la lista con el pedido
        Parametros:
            - compra: lista con los datos del articulo 
            - articulo_exis: lista que se quiere eliminar
        Retorno
            - retorno, cli_carro si es correcta la validación
                       None si no es correcta
        """   
                
        cantidad = input('\nCuantos quiere comprar: ')
        
        try:

            if int(cantidad) > int(compra[-1]): # validación de stock de producto inferior a unidades solicitadas
                print(f'Lo sentimos solo quedan {compra[-1]} unidades de {compra[1]}')
                return None
            elif int(cantidad) <= 0 : # validación de unidades solicitadas mayor a 0
                print(f'Lo sentimos, no podemos servir {cantidad} unidades de {compra[1]}')
                return None
            else:
                total = int(cantidad) * int(compra[2])
                lista_comp = [compra[0],compra[1],compra[2],cantidad,total]
                return lista_comp
        except ValueError:
                print('\nLa canatidad debe ser un número entero.\n Por favor introduzca un valor correcto ')
                return None            

def borra_carro(li_carro,articulo_exis):
        """
        Función que borra una lista de una lista de listas
        Parametros:
            - li_carro: lista de listas (pedidos carro)
            - articulo_exis: lista que se quiere eliminar
        Retorno
            - retorno, cli_carro
        """             
        pedido_id = articulo_exis[0]

        for i, articulo in enumerate(li_carro):
            if articulo[0]  == pedido_id:
                del li_carro[i]
                break

        return li_carro

def valida_articulo_ya_pedido(li_carro,prod_id):
        """
        Función que busca una lista de una lista de listas 
                dada la primera posición de la lista a buscar
        Parametros:
            - li_carro: lista de listas (pedidos carro)
            - prod_id: rimera posición de la lista a buscar (id del producto de stock)
        Retorno
            - retorno, 
                - Si se encuentra      articulo (lista a la que pertenece prod_id)
                - Si no se encuentra   None
        """             
        for articulo in li_carro:
            if articulo[0] == prod_id:
                return articulo
        return None    


def guarda_diccio_values(dicci,lista_k,lista_v):
        """
        Función que guarda x posciones de un diccionario 
        Parametros:
            - lista_k: lista k)
            - lista_v: valores
            - dicci: diccionario a cargar
        Retorno
            - Sin retorno, carga el diccionario
        """             
        for indice, clave in enumerate(lista_k):  
            dicci[clave] = lista_v[indice]

        # print(dicci)    


def elimina_artiuculo(carro,dicci):
        """
        Función que elimina un articulo del carro y actualiza el stock
        Parametros:
            - carro: lista carro
            - dicci: diccionario stock
        Retorno
            - Sin retorno, carga el diccionario
        """            
        # print(f'---------------------------------------carro ini      {carro}')
        if len(carro) <= 0:
            print('\n No se ha pedído ningún artículo')
        else:
            carro = ut.ordena_lista(carro)
            ut.pinta_lista_carro_formato(carro)
            borrar = input('\n¿Que "id" desea eliminar? ')
            articulo_exis = valida_articulo_ya_pedido(carro,borrar)
            if articulo_exis == None:
                 print(f'\nEl artículo con id {borrar} no existe en su pedido ')
            else:
                borra_carro(carro,articulo_exis )
                cantidad = int(articulo_exis[3])
                st.actualizar_stock(dicci, borrar, cantidad,operacion = 'S')
                
        # print(f'---------------------------------------carro fin      {carro}')
        return carro



def fin_compra(carro,prod_dic_mem):
        archivo_salida = 'historial_compras.txt'
        ruta = ut.carga_ruta(archivo_salida)
        escri = ut.param_archivos('txt','a') # tipo a escribe al final
        total = 0

        with ruta.open(**escri) as f:
            for i, valor in enumerate(carro):
                total += int(valor[4])  
                f.write(str(valor) + '\n')  

            f.write('\nEl precio total del pedido es de: ' + str(total))
            f.write('\nTodas las compras superiores a 150 € tienen el 2% de descuento\n')

            if total > 150:
                descuento = (total * 2) / 100
                precio_fin = total - descuento
                f.write('\nAplicado el descuento de: {:.2f} €, el total queda en {:.2f} €'.format(descuento, precio_fin))
                f.write('\n\n')