import os

def borra():
        if os.name == 'nt':
            os.system('cls')
        else:
            os.system('clear')       
    
def contar_palabras(texto):
        palabras = texto.split()
        cantidad = len(palabras)
        
        return cantidad
        
def invertir_texto_letras(texto):
        frase_invertida =''
        for letra in texto:
            frase_invertida = letra + frase_invertida 

        return frase_invertida     

def invertir_texto_palabras(texto):
    palabras = texto.split()
    frase_invertida =''

    for palabra in palabras:
        frase_invertida = palabra + ' ' + frase_invertida 

    return frase_invertida   

def invertir_texto_palabras_reverse(texto): # En palabras
        lista = texto.split() 
        lista.reverse() 
        frase_invertida = ' '.join(lista)

        return frase_invertida

def invertir_texto_formato(texto): # En letras
        return texto[::-1]

def es_palindromo(texto):
    letras_invertida = ''

    for letra in texto:
        letras_invertida = letra + letras_invertida 

    return letras_invertida

    # if texto.lower() == letras_invertida.lower():
    #     print (f'la palabra {texto} es un palíndromo')
    # else:
    #     print (f'la palabra {texto} NO es un palíndromo')