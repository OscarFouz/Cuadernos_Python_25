'''
Propiedades: acceso controlado a atributos

Crea una clase `Rectangulo` con atributos `_ancho` y `_alto`.

Crea una propiedad `area` que calcule el área y un setter que permita actualizar `alto` solo si es mayor que 0.

'''

class Rectangulo:
    def __init__(self,ancho,alto):
        self._ancho = ancho
        self._alto = alto

    @property
    def area(self):
        return self._ancho * self._alto
       
    @property
    def alto(self):
        return self._alto

    @alto.setter
    def alto(self,valor):
        if valor > 0:
            self._alto += valor
        else:
            print('La altura debe ser mayor que 0')



rectan = Rectangulo(3,5)
print(f'El área inicial del rectangulo es: {rectan.area}')
rectan.alto = -3
rectan.alto = 6
print(f'El área modificada del rectangulo es: {rectan.area}')


