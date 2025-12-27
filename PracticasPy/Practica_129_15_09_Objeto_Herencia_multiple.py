'''

Crea una clase `Volador` con método `volar()`.

Crea una clase `Pajaro` que herede de `Animal` y `Volador`.

Comprueba que el objeto puede usar métodos de ambas clases.
'''

class Animal:
    def __init__(self,raza):
        self.raza = raza
    
    def muestra_raza(self):
        return self.raza

class Volador:
    def volador(self):
        return 'vuela'
       
class Pajaro(Animal,Volador):
    def __init__(self, raza):
        super().__init__(raza)

pajaro = Pajaro('abejaruco')
print(f'El animal es un {pajaro.raza} y como es un pajaro {pajaro.volador()}')

