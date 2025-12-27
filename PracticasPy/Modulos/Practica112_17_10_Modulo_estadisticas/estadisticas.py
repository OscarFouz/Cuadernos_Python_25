import os
import statistics as stt

def borra():
        if os.name == 'nt':
            os.system('cls')
        else:
            os.system('clear')  

def media(lista):
     # total = sum(lista)
     # cuantos = len(lista)
     # resultado = total / cuantos
     # return resultado
     media = stt.mean(lista)
     return media

def mediana(lista):
     # cuantos = len(lista)
     # if cuantos % 2 == 0: # es par
     #      pass
     # else: # impar
     #      poscion = (cuantos- 1) / 2
     #      mediana = lista[poscion]

     # return mediana
     mediana = stt.median(lista)
     return mediana

def mayor(lista):
      larga = max(lista)
     
      return larga

def menor(lista):
     corta = min(lista)

     return corta