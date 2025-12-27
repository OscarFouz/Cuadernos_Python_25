'''
3  Analizador de archivos mixtos

Crea un programa que busque todos los archivos `.txt` dentro de una carpeta `datos/` y muestre:

* Cuántos archivos hay
* El total de líneas entre todos ellos
* Las 5 palabras más frecuentes en conjunto
'''
from pathlib import Path
import csv
import os

def borra():
        if os.name == 'nt':
            os.system('cls')
        else:
            os.system('clear')  

def param_archivos(exten,tipo):
    codigo = 'utf-8'
    if exten == 'csv':
        return {
            'mode': tipo,
            'newline': '',
            'encoding': codigo
            }
    elif exten == 'txt':
        return {
            'mode': tipo,
            'encoding': codigo
            }  
    elif exten == 'json':
        return {
            'mode': tipo,
            'encoding': codigo
            }          

def ls(ruta = Path.cwd()):
    return [arch.name for arch in Path(ruta).iterdir() if arch.is_file()]

def carga_ruta():
    # Obtiene el directorio actual donde se ejecuta el script
    dir_actual = Path(__file__).parent
    # Construye la ruta deseada
    ruta = Path(dir_actual) / 'datos' 
    ruta.parent.mkdir(exist_ok=True)  # crea la carpeta 'datos' si no existe en el raiz
    return ruta

borra()
ruta = carga_ruta()

escri = param_archivos('txt','w')
lectu = param_archivos('txt','r')
buscado = 'txt'
cont = 0
num_lineas = 0
texto_total = ''

contenido = ls(ruta)

# archivos = list(contenido.glob('*.txt')) # mirar glob como funciona
# print(archivos)

for archi in contenido:
    indice_punto = archi.rfind('.')
    extension = archi[indice_punto +1:]
    
    if extension == buscado:
        cont += 1
        ruta1 = ruta / archi
        with open(ruta1,**lectu) as f:
            texto = f.read()
            num_lineas = num_lineas + texto.count('\n') + 1 
            
            # texto_total.extend(texto.lower().split()) # mirar extend como funciona
            texto_total += texto.replace('\n',' ')  
            texto_total = texto_total.lower()

    # Separar en palabras
    palabras = texto_total.split()    
    orden = sorted(palabras)

    contador = {}
    for palabra in orden:
        contador[palabra] = contador.get(palabra,0) + 1
    
    mas_frecuentes = sorted(contador.items(), key=lambda x: x[1], reverse=True)

    # prime5 = mas_frecuentes[:5]
    # for palabra, cantidad in prime5:
    #     print(f"{palabra}: {cantidad}")

    cuantas = {}
    for palabra in orden:
        if palabra in cuantas:
            cuantas[palabra] += 1
        else:
            cuantas[palabra] = 1
    
    ordenadas = sorted(cuantas.items(), key=lambda x: x[1], reverse=True)

print(f'Hay {cont} archivos txt del directorio datos y contienen {num_lineas} líneas')
print(f'Las palabras que más se repiten son :')
prime5 = ordenadas[:5]
for palabra, cantidad in prime5:
    print(f"{palabra}: {cantidad}")

    # contador = Counter(palabras)
    # # Mostrar las 5 más comunes
    # mas_comunes = contador.most_common(5)
    # print('\nLas 5 palabras más frecuentes son:')
    # for palabra, frecuencia in mas_comunes:
    #     print(f'{palabra}: {frecuencia} veces'    




