''' Mini Project Analizador de compras
    Objetivo
    Crear un programa que permita a un usuario “comprar” productos de una tienda, 
    validando si existen, calculando el precio total y controlando si supera un presupuesto máximo.
    Este proyecto utiliza estructuras secuenciales, condicionales, operaciones con números, 
    strings y listas
'''
import os
if os.name == 'nt':
    os.system('cls')
else:
    os.system('clear')

productos = ["manzana", "platano", "pan", "leche", "huevo"]
precios = [1.2, 0.8, 1.5, 1.0, 0.2]
# precios = [1.2, 0.8, 1.5, 1.0, 20.2] # para provar la salida de presupuesto
comprados = []
no_comprados = []
total = 0
precio_max = 10
salir = 0 

compras = str(input('Introduzca 5 productos a comprar separado por espacio ')).lower().split()
# print(f'productos = {productos}')
# print(f'precios = {str(precios)}')
# print(f'compras = {compras}')

if len(compras) != 5:
    print('Se deben comprar 5 artículos')
else:
    no_comprados = compras.copy()

    for compra in compras:
        for indice, producto in enumerate(productos):
            if compra == producto:
                total = total + precios[indice]
                if total > precio_max:
                    print(f'Se ha sobrepasado el presupuesto de {str(precio_max)}')
                    total = total - precios[indice]
                    salir = 1
                    pass
                else:
                    comprados.append(compra)
                    no_comprados.remove(compra)
                    # pass
        if salir == 1:
            pass
    if salir == 1:
        pass

    print(f'Del pedido realizado {compras}')
    print(f'Sobre las existencias de productos = {productos}')
    print(f'Se ha comprado {comprados}')
    print(f'El total gastado es {str(total)}')
    print(f'No se ha podido entregar  {no_comprados}')

