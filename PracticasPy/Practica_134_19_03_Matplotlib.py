'''
Matplotlib

1. Dibuja un gráfico de barras mostrando los productos y sus totales.
2. Dibuja un histograma de los precios de los productos.
3. Dibuja un gráfico de dispersión de Precio vs Cantidad.
'''
# imports
import matplotlib.pyplot as plt

Producto=['A','B','C']
Precio= [10,20,30]
Cantidad= [26,32,16]

plt.bar(Producto,Precio, color='pink')   # color aplicado aquí
plt.title('Precios por productos')
plt.xlabel('Productos')
plt.ylabel('Precios (€)')
plt.grid(True)
plt.show()

plt.hist(Precio, color = 'red')
plt.title('Histograma de precios')
plt.xlabel('Precio')
plt.ylabel('Frecuencia')
plt.grid(True)
plt.show()

plt.scatter(Precio, Cantidad, color = 'green', marker= 'X')
plt.title('Histograma de precios')
plt.xlabel('Precio')
plt.ylabel('Cantidad')
plt.grid(True)
plt.show()