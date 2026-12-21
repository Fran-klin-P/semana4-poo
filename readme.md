# Sistema Básico de Gestión de Restaurante (POO en Python)

**Estudiante:** Franklin Mauricio Peralta Neira

## Descripción del sistema
Este proyecto implementa un sistema básico de gestión de un restaurante aplicando los principios de Programación Orientada a Objetos (POO) en Python. Permite modelar productos del menú y clientes, registrarlos en un servicio central de restaurante y mostrar la información organizada en consola, demostrando el uso de clases, constructores (`__init__`), métodos, representación de texto (`__str__`) e importaciones entre módulos.

## Estructura del proyecto
```text
sistema-restaurante-poo/
├── restaurante_app/
│   ├── modelos/
│   │   ├── producto.py    # Clase Producto (entidad del menú)
│   │   └── cliente.py     # Clase Cliente (entidad del consumidor)
│   ├── servicios/
│   │   └── restaurante.py # Clase Restaurante (gestión de registros)
│   └── main.py            # Punto de entrada y prueba del sistema
└── README.md