'''
Herencia simple y polimorfismo

Crea una clase `Animal` con método `hablar()`.

Crea las subclases `Perro` y `Gato` que redefinan `hablar()` de manera diferente.

Crea una lista con instancias de ambas y llama al método `hablar()` para cada objeto.

'''

class Animal:
    def hablar(self):
        pass
    
class Perro(Animal):
    def hablar(self):
        return 'Guau'

class Gato(Animal):
    def hablar(self):
        return 'Miau'

animales = [Perro(),Gato()]

for animal in animales:
    print(animal.hablar())