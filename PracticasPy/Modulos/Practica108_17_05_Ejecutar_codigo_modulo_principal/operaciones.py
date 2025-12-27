def sumar(a,b):
    return a + b

def restar(a,b):
    return a - b

def main():
    suma = sumar(1,2)
    resta = restar(5,2)
    print(f'sumar {suma} resta {resta}')
    
print('Se ejecuta simplemente importando el módulo')

if __name__ == "__main__":
    print('Ejecutando como programa principal')
    main()