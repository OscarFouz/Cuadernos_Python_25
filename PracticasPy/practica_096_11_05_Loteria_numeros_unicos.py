'''
5 Lotería de números únicos

Haz un programa que:

* Genere con una función una combinación de 6 números aleatorios distintos entre 1 y 49 (usa `random`).
* Pida al usuario que introduzca su propia combinación (6 números).
* Compare ambas y muestre:
  * Cuántos aciertos tuvo.
  * Los números acertados (si los hay).

'''
import random

# def pinta(texto, valor):
#         print(f'{texto} {valor}')

def sorteo(lista = None):
    if lista == None:
        lista = []
    
    for i in range(0,6):
        num = random.randint(1, 49)
        lista.append(num)
    return lista

def genera_convinacion():
    return set(random.sample(range(1,49),6))


def pinta_lista(lista):
      for i, valor in enumerate(lista):
          print(f'{i+1}.- {valor}')     

valores = []
apuesta = []
cont = 0

valores = sorteo()
print(valores)
while cont < 7:
    entrada = int(input('\nIntroduce 1 numeros del 1 al 49 '))
    try:
        if entrada > 0 and entrada < 50:
            apuesta.append(entrada)
            cont += 1
            # print(f'contador {cont}')
        else:
            print('\nEl número no está comprendido entre 1 y 49')
    except ValueError:
        print(f'\nLa opción introducida es erronea, debe ser un valor numérico')



# pinta('apuesta', valores)
con_sorteo = set(valores)
con_apuesta = set(apuesta)
aciertos = con_sorteo & con_apuesta
cuantos = len(aciertos)
# print(f'valores {valores}')
# print(f'apuesta {apuesta}')
# print(f'aciertos {aciertos}')
# print(f'cuantos {cuantos}')

if cuantos > 0:
    print(f'Has acertado {cuantos} números, que son: {aciertos}')
else:
    print('No se ha acertado ninguno')

# solución diferente con sample en el random
con_sorteo = genera_convinacion()
print(con_sorteo)
aciertos = con_sorteo & con_apuesta
cuantos = len(aciertos)
if cuantos > 0:
    print(f'Has acertado {cuantos} números, que son: {aciertos}')
else:
    print('No se ha acertado ninguno')


