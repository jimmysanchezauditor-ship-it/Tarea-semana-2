class CuentaBancaria:
    """Representa una cuenta bancaria simple."""

    def __init__(self, titular, numero_cuenta, saldo=0.0):
        
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self._saldo = saldo 

    def depositar(self, monto):
        if monto > 0:
            self._saldo += monto
            print(f"Depósito de ${monto:.2f} realizado. Saldo actual: ${self._saldo:.2f}")
        else:
            print("El monto a depositar debe ser mayor que cero.")

    def retirar(self, monto):
        if monto <= 0:
            print("El monto a retirar debe ser mayor que cero.")
        elif monto > self._saldo:
            print("Fondos insuficientes.")
        else:
            self._saldo -= monto
            print(f"Retiro de ${monto:.2f} realizado. Saldo actual: ${self._saldo:.2f}")

    def obtener_saldo(self):
        return self._saldo

    def mostrar_informacion(self):
        print("-" * 35)
        print(f"Titular: {self.titular}")
        print(f"N° de cuenta: {self.numero_cuenta}")
        print(f"Saldo: ${self._saldo:.2f}")
        print("-" * 35)

if __name__ == "__main__":
   
    cuenta1 = CuentaBancaria("Jimmy Sanchez", "001-234567", 500.00)
   
    cuenta2 = CuentaBancaria("María Pérez", "001-987654")

    cuenta1.mostrar_informacion()
    cuenta1.depositar(150)
    cuenta1.retirar(100)
    cuenta1.retirar(1000)

    cuenta2.mostrar_informacion()
    cuenta2.depositar(300)
    print("Saldo de la cuenta 2:", cuenta2.obtener_saldo())
    cuenta2.mostrar_informacion()