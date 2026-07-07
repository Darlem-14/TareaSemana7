# Restaurante App

## Datos del estudiante

Nombre completo: TU NOMBRE COMPLETO

Carrera: Ingeniería en Tecnologías de la Información

Asignatura: Programación Orientada a Objetos

---

## Descripción del sistema

Restaurante App es una aplicación desarrollada en Python utilizando Programación Orientada a Objetos. El sistema permite registrar, listar y buscar productos y clientes de un restaurante mediante un menú interactivo ejecutado desde consola.

El objetivo principal es demostrar la creación de objetos a partir de datos ingresados por el usuario, aplicando constructores, decoradores, clases de datos y una estructura modular organizada por capas.

---

## Estructura del proyecto

```text
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
└── main.py
```

### Descripción de cada archivo

- **producto.py:** contiene la clase Producto.
- **cliente.py:** contiene la clase Cliente implementada con @dataclass.
- **restaurante.py:** contiene la clase Restaurante encargada de administrar los registros.
- **main.py:** contiene el menú interactivo y la ejecución principal del sistema.

---

## Uso del constructor en la clase Producto

La clase Producto utiliza un constructor tradicional `__init__` para inicializar los atributos necesarios al momento de crear un objeto.

```python
def __init__(self, nombre, precio):
    self.nombre = nombre
    self.precio = precio
```

Este constructor permite que cada producto sea creado con un nombre y un precio definidos por el usuario.

---

## Uso de @property y @setter

La clase Producto implementa los decoradores `@property` y `@setter` para controlar el acceso al atributo precio.

```python
@property
def precio(self):
    return self._precio
```

```python
@precio.setter
def precio(self, valor):
    if valor > 0:
        self._precio = valor
```

Esto permite validar que el precio sea mayor que cero antes de almacenarlo.

---

## Uso de @dataclass en la clase Cliente

La clase Cliente utiliza el decorador `@dataclass` para simplificar la creación de objetos y reducir la cantidad de código necesario.

```python
from dataclasses import dataclass

@dataclass
class Cliente:
    nombre: str
    cedula: str
```

El uso de `@dataclass` genera automáticamente métodos como `__init__`, facilitando la definición de clases que almacenan datos.

---

## Descripción del menú interactivo

El sistema presenta un menú de opciones que permite:

1. Registrar productos.
2. Registrar clientes.
3. Listar productos.
4. Listar clientes.
5. Buscar productos.
6. Buscar clientes.
7. Salir del sistema.

Cada opción solicita información al usuario y ejecuta la acción correspondiente dentro del sistema.

---

## Reflexión

La creación de objetos a partir de datos ingresados por el usuario es fundamental en la Programación Orientada a Objetos porque permite representar entidades reales dentro de una aplicación. Mediante este enfoque, la información se organiza de manera estructurada y facilita la reutilización, mantenimiento y escalabilidad del software. Además, ayuda a comprender cómo los datos pueden transformarse en objetos que interactúan entre sí para resolver problemas de forma eficiente.