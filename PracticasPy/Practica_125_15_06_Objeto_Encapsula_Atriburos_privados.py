'''
Encapsulamiento: atributos privados

Crea una clase `CuentaBancaria` con atributos `titular` y `__saldo`.

Implementa métodos para consultar el saldo y realizar depósitos, sin permitir acceso directo al atributo privado.
'''

class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular #atributo público
        self.__saldo = saldo #atributo privado
        
    @property
    def saldo(self):
        return self.__saldo

    @saldo.setter
    def deposito(self,valor)    :
        if valor > 0:
            self.__saldo += valor
            return self.__saldo
        else:
            return 'El depósito debe ser superior a 0'
        
# Juego de pruebas
cuenta = CuentaBancaria('Luis', 500)
print(f'El saldo inicial es de {cuenta.saldo}')
cuenta.deposito = 150
print(f'El saldo actual es de {cuenta.saldo}')
# si se quiere acceder desde fuera no se puede
print(cuenta.saldo())



