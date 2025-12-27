'''
calculadora_simple.py
Autor: Oscar Fouz
Descripción: Archivo de pruebas para git
Fecha: 28/10/2025
'''

def sumar(a,b):
    return a+b

def restar(a,b):
    return a-b

def multiplicar(a,b):
    return a*b


def dividir(a,b):
    if b == 0:
        return "Error divisor = 0"
    else:
        return a/b
        
def multiplicar(a,b):
    return a^b
        
    
def main():
    print('Calculadora simple')
    x = float(input('Introduce un número: '))
    y = float(input('Introduce un número: '))

    print(f'suma: {sumar(x,y)}')
    print(f'resta: {restar(x,y)}')
    print(f'multiplicación: {multiplicar(x,y)}')
    print(f'división: {dividir(x,y)}')


if __name__ == '__main__':
    main()