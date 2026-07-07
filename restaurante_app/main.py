from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def menu():

    restaurante = Restaurante()

    while True:

        print("\n===== RESTAURANTE APP =====")
        print("1. Registrar producto")
        print("2. Registrar cliente")
        print("3. Listar productos")
        print("4. Listar clientes")
        print("5. Buscar producto")
        print("6. Buscar cliente")
        print("7. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":

            nombre = input("Nombre del producto: ")
            precio = float(input("Precio: "))

            producto = Producto(nombre, precio)
            restaurante.registrar_producto(producto)

            print("Producto registrado correctamente.")

        elif opcion == "2":

            nombre = input("Nombre del cliente: ")
            cedula = input("Cédula: ")

            cliente = Cliente(nombre, cedula)
            restaurante.registrar_cliente(cliente)

            print("Cliente registrado correctamente.")

        elif opcion == "3":

            restaurante.listar_productos()

        elif opcion == "4":

            restaurante.listar_clientes()

        elif opcion == "5":

            nombre = input("Ingrese el nombre del producto: ")

            producto = restaurante.buscar_producto(nombre)

            if producto:
                print(producto)
            else:
                print("Producto no encontrado.")

        elif opcion == "6":

            cedula = input("Ingrese la cédula: ")

            cliente = restaurante.buscar_cliente(cedula)

            if cliente:
                print(cliente)
            else:
                print("Cliente no encontrado.")

        elif opcion == "7":

            print("Programa finalizado.")
            break

        else:

            print("Opción inválida.")


menu()