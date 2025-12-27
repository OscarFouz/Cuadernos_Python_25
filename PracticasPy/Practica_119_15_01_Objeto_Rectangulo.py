class Rectangulo():
    def __init__(self, base, altura):
        self._base = base
        self._altura = altura
        self.area = 0
        self.perimetro = 0

    def base(self):
        return self._base

    def altura(self):
        return self._altura

    def calcular_area(self):
        self.area = self.base() * self.altura()
        return f'El área del rectángulo de base {self.base()} y altura {self.altura()} es {self.area}'

    def calcular_perimetro(self):
        self.perimetro = (self.base() * 2) + (self.altura() * 2)
        return f'El perímetro del rectángulo de base {self.base()} y altura {self.altura()} es {self.perimetro}'
        

rectangulo = Rectangulo(2, 5)

print(rectangulo.calcular_area())
print(rectangulo.calcular_perimetro())


