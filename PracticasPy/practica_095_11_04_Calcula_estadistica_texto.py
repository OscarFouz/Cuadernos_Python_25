'''
4 Calculadora de estadísticas de texto

Escribe una función que reciba una cadena de texto y devuelva:

* Número total de caracteres.
* Número de palabras.
* Número de vocales.
* La palabra más larga.

Después, pide un texto al usuario y muestra las estadísticas calculadas.

'''

def calculo_textos(texto):
        vocal = 'aeiouáéíóú'
        work_lista = []
        cont_car = 0
        larga = 0
        cont_voc = 0
        cont_pal = 0

        print(f'texto {texto}')

        for i in texto:
            if i.lower() in vocal:
                cont_voc += 1  
            
            if i.lower() !='':
                cont_car += 1

        work_lista = texto.split()
        cont_pal = len(work_lista)
        larga = max(work_lista, key=len)
        lista = [cont_car,cont_pal,cont_voc,larga]
        return lista
    

def pinta_lista(lista):
      for i, valor in enumerate(lista):
          print(f'{i+1}.- {valor}')     

valores = []
    
entrada = input('\nIntroduzca un texto: ')
valores = calculo_textos(entrada)

print(valores)
print(f'En el texto "{entrada}" hay {valores[1]} palabras, de las cuales la mas larga es {valores[3]} compuestas por {valores[0]}  caracteres de los cuales {valores[2]} son vocales')    