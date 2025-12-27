'''
 Pandas

1. Crea un DataFrame con las columnas: 'Producto', 'Precio', 'Cantidad'.
2. Calcula el total por producto y añade una columna 'Total'.
3. Filtra los productos cuyo total sea mayor que 50.
'''
# imports
import pandas as pd

df = pd.DataFrame ({
    'Producto':['A','B','C'],
    'Precio':[10,20,30],
    'Cantidad':[2,54,63]
})

df['Total'] = df['Precio'] * df['Cantidad']
print(df)

filtro = df[df['Total'] > 50]
print(f'Los productos con más de 50 en total son {filtro}')