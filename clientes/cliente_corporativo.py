from clientes.cliente import Cliente
from validaciones.validaciones import validar_empresa

class ClienteCorporativo(Cliente):
    def __init__(self, nombre, email, telefono, direccion, empresa):
        super().__init__(nombre, email, telefono, direccion)
        self.empresa = empresa

    @property
    def empresa(self):
        return self._empresa

    @empresa.setter
    def empresa(self, valor):
        validar_empresa(valor)
        self._empresa = valor

    def tipo(self):
        return "Corporativo"

    def __str__(self):
        return super().__str__() + f" - Empresa: {self.empresa}"

