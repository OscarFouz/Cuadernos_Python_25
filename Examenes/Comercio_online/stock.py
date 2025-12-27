import csv
import os


def carga_stock(ruta,escri):
        """
        Función que escribe un csv para carga inicial
        Parametros:
            - ruta: ruta del archivo
            - escri: parametros necesarios para abrir 
                    archivo en modo escritura
        Retorno
            - Sin retorno, escribe archvo
        """               
        with ruta.open(**escri) as f:
            writer = csv.writer(f,)
            writer.writerows([
                ['id','producto','precio','stock'],
                ['1','altavoz','45','20'],
                ['2','auriculares','30','15'],
                ['3','cámara web','55','10'],
                ['4','cargador','25','18'],
                ['5','disco duro','80','12'],
                ['6','fuente de alimentación','65','8'],
                ['7','hub USB','20','25'],
                ['8','impresora','120','5'],
                ['9','lector de tarjetas','15','30'],
                ['10','memoria RAM','70','14'],
                ['11','monitor','150','7'],
                ['12','mouse pad','10','40'],
                ['13','ordenador portátil','600','3'],
                ['14','pantalla táctil','200','4'],
                ['15','placa base','70','0'],
                # ['16','procesador','250','5'],
                # ['17','proyector','300','2'],
                # ['18','refrigerador CPU','35','9'],
                # ['19','repetidor WiFi','40','11'],
                # ['20','router','90','13'],
                # ['21','scanner','85','6'],
                # ['22','smartwatch','150','10'],
                # ['23','soporte monitor','25','20'],
                # ['24','tarjeta gráfica','350','4'],
                # ['25','power bank','115','5'],
                # ['26','teclado','12','25'],
                # ['27','unidad SSD','95','8'],
                # ['28','ventilador','18','22'],
                # ['29','webcam HD','60','9'],
                 ['30','zócalo CPU','5','50']
            ])

def carga_stock_mem(ruta,lectu):
    """
    Función que carga un diccionario con listas a partir de un csv
    Parametros:
        - ruta: ruta del archivo
        - lectu: parametros necesarios para abrir 
                archivo en modo lectura
    Retorno
        - retorno, filas (diccionario con todas las 'filas' del csv)
    """      
    with ruta.open(**lectu) as f:
        reader = csv.DictReader(f)
        filas = list(reader)  # Guarda todas las filas en un diccionario

    return filas

def pinta_stock_mem(dicci):
        """
        Función que pinta en consola un diccionario 
        Parametros:
            - dicci: diccionario a pintar

        Retorno
            - rsin retorno, solo escribe 
        """         

        id_len = 5
        producto_len = max(len(item['producto']) for item in dicci) + 5
        precio_len = max(len(item['precio']) for item in dicci) + 5
        stock_len = max(len(item['stock']) for item in dicci) + 5

        # Imprimir encabezado
        print(f"{'Id':<{id_len}} {'Producto':<{producto_len}} {'Precio':<{precio_len}} {'Stock':<{stock_len}}")
        print('-' * (id_len + producto_len + precio_len + stock_len + 8))

        # Iterar correctamente
        for item in dicci:
            print(f"{item['id']:<{id_len}} {item['producto']:<{producto_len}} {item['precio']:<{precio_len}} {item['stock']:<{stock_len}}")


def busca_id_diccio(id_prod,diccio):
        """
        Función busca una lista en un diccionario de llistas
                a partir la primera posición de las listas
        Parametros:
            - id_prod: valor a encontrar
            - diccio: diccionario
        Retorno
            - retorno, 'compra' lista encontrada
                        None si no encuenta la lista
        """               
        compra = []
        encontrado = False
        for producto in diccio:
            if producto['id'] == id_prod:
                compra = [ producto['id'], producto['producto'],producto['precio'],producto['stock']]
                encontrado = True
                return compra
                break
        if not encontrado:
            # print(f'El artículo con id "{id_prod}" no ha sido encontrado')
            return None


def actualizar_stock(dicci, id_producto, cantidad,operacion = 'r'):
        """
        Función que actuliza las lineas del diccionario de stock
                en las que los productos se han añadido al carro
        Parametros:
            - dicci: diccionario de stock
            - id_producto: id del producto a modificar
            - cantidad: de productos añadidos al carro de la id
            - oparacion: por defetcto 'r' resta pero se puede añadir 
                        's' para añadir stock en el caso de borrar lineas del carro
                 
        Retorno
            - retorno,el diccionario de stock
        """
        for producto in dicci:
            if producto['id'] == id_producto:
                stock_actual = int(producto['stock'])
                if operacion == 'r':
                     nuevo_stock = stock_actual - int(cantidad)
                else:
                    nuevo_stock = stock_actual + int(cantidad)
    
                producto['stock'] = str(nuevo_stock)
                
                return dicci  
            
def modifica_stock(ruta,escri,dicci):
    """
    Función que borra el archvio csv con los valores antiguos
    Parametros:
            - ruta: ruta del archivo
            - escri: parametros necesarios para abrir 
                    archivo en modo escritura
    Retorno
            - retorno,sin retorno borra y escribe archivo
    """
    if os.path.exists(ruta):
        with ruta.open(**escri) as f:
            writer = csv.writer(f,)
            writer.writerow(['id', 'producto', 'precio', 'stock'])
        
            for producto in dicci:
                writer.writerow([producto['id'], producto['producto'], producto['precio'], producto['stock']])

