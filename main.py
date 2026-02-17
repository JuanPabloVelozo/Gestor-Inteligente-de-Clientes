import os

from clientes.cliente_regular import ClienteRegular
from clientes.cliente_premium import ClientePremium
from clientes.cliente_corporativo import ClienteCorporativo
from validaciones.validaciones import (
    validar_nombre,
    validar_email,
    validar_telefono,
    validar_direccion,
    validar_descuento,
    validar_empresa
)
from excepciones.excepciones import ValidacionError
from logs.logs import registrar_log

clientes = []


# Funcion generica para pedir y validar

def pedir_validado(mensaje, funcion_validacion):
    while True:
        valor = input(mensaje)
        try:
            funcion_validacion(valor)
            return valor
        except ValidacionError as e:
            print(f" {e}, intenta de nuevo")

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Pantalla limpia")


# Funciones para crear clientes
def crear_cliente_regular():
    nombre = pedir_validado("Nombre: ", validar_nombre)
    email = pedir_validado("Email: ", validar_email)
    telefono = pedir_validado("Telefono: ", validar_telefono)
    direccion = pedir_validado("Direccion: ", validar_direccion)

    cliente = ClienteRegular(nombre, email, telefono, direccion)
    clientes.append(cliente)
    registrar_log(f"Cliente Regular creado: {email}")
    print("Cliente Regular creado correctamente")

def crear_cliente_premium():
    nombre = pedir_validado("Nombre: ", validar_nombre)
    email = pedir_validado("Email: ", validar_email)
    telefono = pedir_validado("Telefono: ", validar_telefono)
    direccion = pedir_validado("Direccion: ", validar_direccion)

    # Validar descuento
    while True:
        try:
            descuento = int(input("Descuento (%): "))
            validar_descuento(descuento)
            break
        except ValueError:
            print(" Debe ser un numero, intenta de nuevo")
        except ValidacionError as e:
            print(f" {e}, intenta de nuevo")

    cliente = ClientePremium(nombre, email, telefono, direccion, descuento)
    clientes.append(cliente)
    registrar_log(f"Cliente Premium creado: {email}")
    print("Cliente Premium creado correctamente")

def crear_cliente_corporativo():
    nombre = pedir_validado("Nombre: ", validar_nombre)
    email = pedir_validado("Email: ", validar_email)
    telefono = pedir_validado("Telefono: ", validar_telefono)
    direccion = pedir_validado("Direccion: ", validar_direccion)
    empresa = pedir_validado("Empresa: ", validar_empresa)

    cliente = ClienteCorporativo(nombre, email, telefono, direccion, empresa)
    clientes.append(cliente)
    registrar_log(f"Cliente Corporativo creado: {email}")
    print("Cliente Corporativo creado correctamente")

# Listar clientes
def listar_clientes():
    registrar_log("Listado de clientes solicitado")

    if not clientes:
        print("No hay clientes registrados")
        return

    print("\nLISTA DE CLIENTES")
    for c in clientes:
        print(f"- {c} | Tipo: {c.tipo()}")

# Menu principal
def menu():
    registrar_log("Sistema iniciado")

    while True:
        print("\nGESTOR INTELIGENTE DE CLIENTES")
        print("1. Crear cliente regular")
        print("2. Crear cliente premium")
        print("3. Crear cliente corporativo")
        print("4. Listar clientes")
        print("5. Limpiar pantalla")
        print("6. Salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            crear_cliente_regular()
        elif opcion == "2":
            crear_cliente_premium()
        elif opcion == "3":
            crear_cliente_corporativo()
        elif opcion == "4":
            listar_clientes()
        elif opcion == "5":
            limpiar_pantalla()
        elif opcion == "6":
            registrar_log("Sistema finalizado")
            print("Saliendo del sistema...")
            break
        else:
            registrar_log("Opcion invalida seleccionada")
            print("Opcion invalida")

if __name__ == "__main__":
    menu()
