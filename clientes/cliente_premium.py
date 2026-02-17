from clientes.cliente import Cliente
from validaciones.validaciones import validar_descuento

class ClientePremium(Cliente):
    def __init__(self, nombre, email, telefono, direccion, descuento):
        super().__init__(nombre, email, telefono, direccion)
        self.descuento = descuento

    @property
    def descuento(self):
        return self._descuento

    @descuento.setter
    def descuento(self, valor):
        validar_descuento(valor)
        self._descuento = valor

    def tipo(self):
        return "Premium"

    def __str__(self):
        return super().__str__() + f" - {self.descuento}%"
