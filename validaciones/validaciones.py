import re
from excepciones.excepciones import ValidacionError

def validar_email(email):
    if not email or not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        raise ValidacionError("Email invalido")

def validar_telefono(telefono):
    if not telefono or not telefono.isdigit() or len(telefono) < 7:
        raise ValidacionError("Telefono invalido")

def validar_nombre(nombre):
    if not nombre or len(nombre.strip()) < 3:
        raise ValidacionError("Nombre invalido")

def validar_direccion(direccion):
    if not direccion or len(direccion.strip()) < 5:
        raise ValidacionError("Direccion invalida")

def validar_descuento(descuento):
    if descuento < 0 or descuento > 100:
        raise ValidacionError("Descuento fuera de rango (0-100)")

def validar_empresa(empresa):
    if not empresa or not empresa.strip():
        raise ValidacionError("Empresa invalida")

