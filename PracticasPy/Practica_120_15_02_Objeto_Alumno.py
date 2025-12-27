class Alumno():
    def __init__(self, nombre, nota):
        self._nombre = nombre
        self._nota = nota
        self.evaluado = ''
        
    def nombre(self):
        return self._nombre

    def nota(self):
        return self._nota

    def evaluar(self):
        if self.nota() >= 5:
            self.evaluado = 'Aprobado'
        else:
            self.evaluado = 'Suspendido' \
        
        return f'El alumno {self.nombre()} con nota {self.nota()} está {self.evaluado}'
        

alumno1 = Alumno('Ana', 5)
alumno2 = Alumno('Luis', 3)

print(alumno1.evaluar())

print(alumno2.evaluar())


