from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # Crear la instancia principal del servicio
    restaurante = Restaurante("Sabores del Azuay")

    # Crear objetos de tipo Producto
    plato1 = Producto("P01", "Hornado", "Plato fuerte", 6.50)
    plato2 = Producto("P02", "Ceviche de camarón", "Entrada", 7.00)
    bebida1 = Producto("B01", "Jugo de naranjilla", "Bebida", 2.00)

    # Crear objetos de tipo Cliente
    cliente1 = Cliente("0102030405", "Ana Torres", "0991234567")
    cliente2 = Cliente("0105040302", "Luis Mendoza", "0987654321")

    # Registrar productos y clientes en el restaurante
    restaurante.agregar_producto(plato1)
    restaurante.agregar_producto(plato2)
    restaurante.agregar_producto(bebida1)

    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)

    # Mostrar la información organizada en consola
    restaurante.mostrar_menu()
    restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()