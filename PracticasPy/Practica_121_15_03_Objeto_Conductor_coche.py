class Coche:
    def __init__(self, marca, modelo, año):
        self._marca = marca
        self._modelo = modelo

    def marca(self):
        return self._marca

    def modelo(self):
        return self._modelo
        

class Conductor:
    def __init__(self, nombre, coche):
        self._nombre = nombre
        self._coche = coche  # Aquí se asigna el objeto Coche como atributo

    def nombre(self):
        return self._nombre

    def coche(self):
        return self._coche
    
    def presentarse(self):
        return f'Hola mi mombre es {self.nombre()} y tengo un {self.coche().marca()}'
        
        
coche1 = Coche("Toyota", "Corolla", 2020)
conductor = Conductor("Luis", coche1)

print(conductor.nombre())        
print(conductor.coche().marca()) 
print(conductor.presentarse())


      

