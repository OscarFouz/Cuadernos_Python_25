class Animal:
    def __init__(self, nombre, especie):
        self._nombre = nombre
        self._especie = especie
        self.sonido = ""
        

    def nombre(self):
        return self._nombre

    def especie(self):
        return self._especie
        
    def hacer_sonido(self,sonido):
        self.sonido = sonido
        return f'El sonido que hace el {self.especie()} de nombre {self.nombre()} es: {self.sonido}'
    
class Perro(Animal):
    def __init__(self, nombre):
        super().__init__(nombre, especie='perro')

    def ladrar(self):
        return self.hacer_sonido('Guau')
    
class Gato(Animal):
    def __init__(self, nombre):
        super().__init__(nombre, especie='gato')

    def maulla(self):
        return self.hacer_sonido('Miau')    
        
perro1 = Perro('Caco')
gato1 = Gato('Maraña')
print(perro1.ladrar())
print(gato1.maulla())


