class Producto:

    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, valor):
        if valor > 0:
            self._precio = valor
        else:
            raise ValueError("El precio debe ser mayor que cero")

    def __str__(self):
        return f"Producto: {self.nombre} | Precio: ${self.precio:.2f}"