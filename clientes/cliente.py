from validaciones.validaciones import (
    validar_email,
    validar_telefono,
    validar_nombre,
    validar_direccion
)

class Cliente:
    def __init__(self, nombre, email, telefono, direccion):
        self.nombre = nombre
        self.email = email
        self.telefono = telefono
        self.direccion = direccion

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        validar_nombre(valor)
        self._nombre = valor

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, valor):
        validar_email(valor)
        self._email = valor

    @property
    def telefono(self):
        return self._telefono

    @telefono.setter
    def telefono(self, valor):
        validar_telefono(valor)
        self._telefono = valor

    @property
    def direccion(self):
        return self._direccion

    @direccion.setter
    def direccion(self, valor):
        validar_direccion(valor)
        self._direccion = valor

    def __str__(self):
        return f"{self.nombre} - {self.email} - {self.telefono} - {self.direccion}"

    def __eq__(self, other):
        return isinstance(other, Cliente) and self.email == other.email
