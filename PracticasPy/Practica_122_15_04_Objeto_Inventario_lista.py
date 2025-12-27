class Producto:
    def __init__(self, nombre, precio, cantidad):
        self._nombre = nombre
        self._precio = precio
        self._cantidad = cantidad
        

    def nombre(self):
        return self._nombre

    def precio(self):
        return self._precio
    
    def cantidad(self):
        return self._cantidad    
        
    def mostrar_info(self):
        return f'El precio de {self.nombre()} es: {self.precio()} y tengo un {self.cantidad()}'
        
        
productos = []
producto1 = Producto('Naranja',2,12)
producto2 = Producto('Platano',5,15)
producto3 = Producto('Uva',6,100)
producto4 = Producto('Pera',52,54)
producto5 = Producto('Piña',58,36)

productos.append(producto1)
productos.append(producto2)
productos.append(producto3)
productos.append(producto4)
productos.append(producto5)

for indice, producto in enumerate(productos):
    print(producto.mostrar_info())


      

