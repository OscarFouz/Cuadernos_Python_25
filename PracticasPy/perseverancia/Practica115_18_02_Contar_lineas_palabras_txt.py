'''
2 Contar líneas y palabras

Lee un archivo de texto llamado `poema.txt` y muestra:

* El número de líneas
* El número total de palabras
* El número total de caracteres

Si el archivo no existe, muestra un mensaje de error.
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
    ruta.parent.mkdir(exist_ok=True) 
    return ruta

archivo = 'poema.txt' # con este archivo funciona porque existe
# archivo = 'no _existe.txt'  # con este archivo falla porque no existe
ruta = carga_ruta(archivo)

print(f'ruta {ruta}')

lectu = param_archivos('txt','r')

try:
    with ruta.open(**lectu) as f:
        texto = f.read()

    num_lineas = texto.count('\n') + 1
    num_palabras = len(texto.split())
    num_caractes = len(texto)


    print(f'el poema {texto}')
    print(f'Tiene {num_lineas} lineas, {num_palabras} palabras y {num_caractes} caracteres')

except FileNotFoundError:
    print('Error, el archivo no existe')
except Exception as e:
    print('Error inesperado:' , type(e).__name__,e)