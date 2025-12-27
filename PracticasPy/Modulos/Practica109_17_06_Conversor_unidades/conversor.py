import os

def celsius_a_farenhait(valor):
        resultado = (valor * 9 / 5) + 32
        return resultado

def farenhait_a_celsius(valor):
        resultado = (valor - 32) * 5 / 9 
        return resultado
        
def euro_a_dolar(valor):
        cambio = 1.17
        resultado = valor * cambio
        return resultado

def dolar_a_euro(valor):
        cambio = 0.86
        resultado = valor * cambio
        return resultado

def kilometro_a_milla(valor):
        resultado = valor / 1.609
        return resultado

def milla_a_kilometro(valor):
        resultado = valor * 1.609
        return resultado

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
