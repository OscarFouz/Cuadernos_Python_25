'''
1 Guardar notas en un archivo de texto

Crea un programa que pida al usuario tres notas numéricas y las guarde en un archivo de texto llamado `notas.txt`, una por línea.

Luego, abre el archivo y muestra su contenido en pantalla.
'''
from pathlib import Path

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

def carga_ruta(archivo):
    # Obtiene el directorio actual donde se ejecuta el script
    dir_actual = Path(__file__).parent
    # Construye la ruta deseada
    ruta = Path(dir_actual) / 'datos' / archivo
    ruta.parent.mkdir(exist_ok=True)  # crea la carpeta 'datos' si no existe en el raiz
    return ruta


archivo = 'notas.txt'
ruta = carga_ruta(archivo)
escri = param_archivos('txt','w')
lectu = param_archivos('txt','r')
# notas = input('Introduce 3 notas (números enteros) separados por espacio: ').split()
notas = ['3','6','9']

with ruta.open(**escri) as f:
    for nota in notas:
        f.write(nota + '\n')


with ruta.open(**lectu) as f:
    texto = f.read()    
    print(texto)