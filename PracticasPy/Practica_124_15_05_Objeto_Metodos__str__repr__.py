'''

 Métodos especiales: `__str__` y `__repr__`

Crea una clase `Libro` con atributos `titulo`, `autor` y `anio`.

Implementa los métodos especiales `__str__` y `__repr__`.
'''

class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        
    def __str__(self):
        #devuelve una representacion legible del objeto
        return f'{self.titulo} de {self.autor} {self.anio}'
    
    def __repr__(self):
        #devuelve una representacion formar del objeto
        return f'Libro("{self.titulo}", "{self.autor}", "{self.anio}")'

libro1 = Libro('Don Quijote de la Mancha','Miguel de Cervantes', 1678)
print(libro1)
print(repr(libro1))
        



