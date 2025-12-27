import os
import math      

def area_cuadrado(lado):
        print(f'El área de un cuadrado de lado {lado} es de {lado * lado}')            

def area_rectangulo(base,altura):
        print(f'El área de un rectángulo de base {base} y altura {altura} es de {base * altura}')   

def area_circulo(radio):
        print(f'El área de un circulo de radio {radio} es de {math.pi * math.pow(radio,2):.2f}')   

def pinta_menu_lista(listas,titulo):
        print(f'\n\t{titulo}\n')  
        for indice , lista in enumerate(listas):
                print(f'\t{indice + 1}.- {lista} ')
        print('\n')

def borra():
        if os.name == 'nt':
                os.system('cls')
        else:
                os.system('clear')       