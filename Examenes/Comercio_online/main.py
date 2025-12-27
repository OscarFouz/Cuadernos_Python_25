import utils as ut
import stock as st
from pathlib import Path
import carrito as cr


# Definición variables
archivo_carga = 'productos.csv'
archivo_salida = 'historial_compras.txt'
ruta = ut.carga_ruta(archivo_carga)
escri = ut.param_archivos('csv','w')
lectu = ut.param_archivos('csv','r')
titulo_pr = 'Comercio on-line '
menu_pr = ['Listado productos','Añadir carrito','Eliminar carrito','Finalizar compra','Salir aplicación']
control = True
carro = []
lista_carr = ['id','producto','precio','stock']
otro = True


# Programa principal
# Carga de datos
st.carga_stock(ruta,escri)
prod_dic_mem = st.carga_stock_mem(ruta,lectu)
ut.borra()
print(f'-----------------------------------{ruta}')
# print(prod_dic_mem)

while control:
    ut.pinta_menu_lista(titulo_pr,menu_pr)
    opcion = input('\nIntroduzca la opción deseada: ')     
    ut.borra()
    match opcion:
        case '1':
            # st.pinta_stock(ruta,lectu)
            st.pinta_stock_mem(prod_dic_mem)
        case '2':
            st.pinta_stock_mem(prod_dic_mem)
            carro = cr.pedido_nuevo(carro,prod_dic_mem)
            # print(f'\n-------------------------------------carro {carro}')
        case '3':
            carro = cr.elimina_artiuculo(carro,prod_dic_mem)
        case '4':
            cr.fin_compra(carro,prod_dic_mem)
            st.modifica_stock(ruta,escri,prod_dic_mem)
            print('\nGracias por su compra. ¡Hasta pronto! \n')
            control = False
        case '5':
            print('\nHa salido de la aplicación sin compra, ¡Gracias por su vista!\n')
            control = False
        case _:
            print(f'\nLa opcion {opcion} introducida no está contemplada en el menú')                                     