from dataclasses import dataclass

@dataclass
class Cliente:
    nombre: str
    cedula: str

    def __str__(self):
        return f"Cliente: {self.nombre} | Cédula: {self.cedula}"