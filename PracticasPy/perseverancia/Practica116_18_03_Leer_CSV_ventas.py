'''
3 Leer y procesar un CSV de ventas

Crea un archivo `ventas.csv` con las columnas: `producto`, `cantidad`, `precio`.

Luego, léelo y calcula el total de ventas (cantidad × precio por fila).
'''
from pathlib import Path
import csv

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

archivo = 'ventas.csv'
ruta = carga_ruta(archivo)

escri = param_archivos('csv','w')
lectu = param_archivos('csv','r')
cabecera = ['producto','cantidad','precio']
precio_total = 0

try:
    with ruta.open(**escri) as f:
        writer = csv.writer(f,delimiter=',')
        writer.writerow(cabecera)
        writer.writerows([
            ['Anillo','30','58'],
            ['Reloj','61','75'],
            ['Collar','20','53'],
            ['Pulsera','28','24']
        ])

    with ruta.open(**lectu) as f:
        reader = csv.DictReader(f, delimiter=',')
        for fila in reader:
            total = int(fila['cantidad'])*int(fila['precio'])
            precio_total += total

            print(f'El precio total de stock de {fila['producto']} es  {total:.2f} ')
    print(f'El valor total de los artículos es {precio_total}')

except Exception as e:
    print('Error inesperado:' , type(e).__name__,e)