'''
3 Herramientas de texto
Crea un módulo `texttools.py` que contenga:

* `contar_palabras(texto)`
* `invertir_texto(texto)`
* `es_palindromo(texto)`

En un archivo principal, pide una frase al usuario y usa las tres funciones. Muestra los resultados formateados (por ejemplo: “Número de palabras: X”, “Texto invertido: ...”, etc.).
'''
import texttools as tt

# frase_inicial = input('\n Por favor, escriba una frase: ')
frase_inicial = 'No me llames Dolores, llámame Lola a que siempre va sola por Barcelona buscando follón'
frase = frase_inicial

tt.borra()

cuantas = tt.contar_palabras(frase)
print(f'\n La frase {frase} tiene {cuantas} palabras\n')
letras_inv = tt.invertir_texto_letras(frase)
print(f'\n La frase {frase} con las letras invertidas es {letras_inv}\n')
palabras_inv = tt.invertir_texto_palabras(frase)
print(f'\n La frase {frase} con las palabras invertidas es {palabras_inv}\n')
palabras_reverse = tt.invertir_texto_palabras_reverse(frase)
print(f'La frase {frase}  invertida con reverse es {palabras_reverse}')
print(f'La frase {frase}  invertida con formato es {tt.invertir_texto_formato(frase)}')

palindro = tt.es_palindromo(frase)

if palindro == frase:
    print(f'\n La frase {frase} es un palíndromo\n')
else:
    print(f'\n La frase {frase} NO es un palíndromo\n')

    palindro = tt.es_palindromo(frase)

# frase = 'anita lava la tina'.
frase = 'roma amor'
palindro = tt.es_palindromo(frase.strip())

if palindro == frase:
    print(f'\n La frase {frase} es un palíndromo\n')
else:
    print(f'\n La frase {frase} NO es un palíndromo\n')


