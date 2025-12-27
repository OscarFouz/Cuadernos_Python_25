'''
1 Guardar y cargar datos en JSON

Crea una lista de diccionarios con información de varios libros (título, autor, año).

Guárdala en un archivo `libros.json`.

Después, léelo y muestra los títulos ordenados alfabéticamente.
'''
from pathlib import Path
import json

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

archivo = 'libros.json'
ruta = carga_ruta(archivo)

escri = param_archivos('json','w')
lectu = param_archivos('json','r')
# cabecera = ['título','autor','año']

try:

    datos =[
            {
                'titulo': 'Un saco de canicas',
                'autor': 'Joseph Joffo',
                'anyo': '1973'
            },
            {
                'titulo': 'La sombra del viento',
                'autor': 'Carlos Ruiz Zafón',
                'anyo': '2001'
            },
            {
                'titulo': 'El nombre de la rosa',
                'autor': 'Umberto Eco',
                'anyo': '1980'
            },
            {
                'titulo': 'Tokio Blues',
                'autor': 'Haruki Murakami',
                'anyo': '1987'
            }
        ]

    with ruta.open(**escri) as f:
        json.dump(datos,f,ensure_ascii= False,indent=3)

    with ruta.open(**lectu) as f:
        cargado = json.load(f)
        ordenados = sorted(cargado, key=lambda x: x['titulo'])
        # ordenados = sorted([libro[['titulo']]])
        # Encontrar el título más largo
        tit_largo = len(max(cargado, key=lambda x: len(x['titulo']))['titulo']) + 5
        # Encontrar el autor más largo
        aut_largo = len(max(cargado, key=lambda x: len(x['autor']))['autor']) + 5

        # Imprimir encabezado
        # print(f"{'Titulo':<25} {'Autor':<25} {'Año':<4}")
        # print('-' * 60)
        print(f"{'Titulo':<{tit_largo}} {'Autor':<{aut_largo}} {'Año':<4}")
        print('-' * (tit_largo + aut_largo + 4))

        # Imprimir cada libro
        for libro in ordenados:
            # print(f"{libro['titulo']:<25} {libro['autor']:<25} {libro['anyo']:<4}")
             print(f"{libro['titulo']:<{tit_largo}} {libro['autor']:<{aut_largo}} {libro['anyo']:<4}")

except Exception as e:
    print('Error inesperado:' , type(e).__name__,e)