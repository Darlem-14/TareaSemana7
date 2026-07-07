from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:

    def __init__(self):
        self.productos = []
        self.clientes = []

    def registrar_producto(self, producto):
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def listar_productos(self):
        if not self.productos:
            print("\nNo existen productos registrados.")
        else:
            print("\nLISTA DE PRODUCTOS")
            for producto in self.productos:
                print(producto)

    def listar_clientes(self):
        if not self.clientes:
            print("\nNo existen clientes registrados.")
        else:
            print("\nLISTA DE CLIENTES")
            for cliente in self.clientes:
                print(cliente)

    def buscar_producto(self, nombre):
        for producto in self.productos:
            if producto.nombre.lower() == nombre.lower():
                return producto
        return None

    def buscar_cliente(self, cedula):
        for cliente in self.clientes:
            if cliente.cedula == cedula:
                return cliente
        return None