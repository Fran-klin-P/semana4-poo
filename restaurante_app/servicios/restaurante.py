from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """Servicio encargado de administrar los productos y clientes del restaurante."""

    def __init__(self, nombre: str):
        # Constructor que inicializa el nombre y las listas de registro
        self.nombre = nombre
        self.productos: list[Producto] = []
        self.clientes: list[Cliente] = []

    def agregar_producto(self, producto: Producto) -> None:
        # Agrega un objeto Producto al menú del restaurante
        self.productos.append(producto)

    def registrar_cliente(self, cliente: Cliente) -> None:
        # Agrega un objeto Cliente a la lista de clientes registrados
        self.clientes.append(cliente)

    def mostrar_menu(self) -> None:
        # Imprime todos los productos disponibles de forma organizada
        print(f"\n--- MENÚ DE {self.nombre.upper()} ---")
        if not self.productos:
            print("No hay productos registrados.")
            return
        for producto in self.productos:
            print(f"  - {producto}")

    def mostrar_clientes(self) -> None:
        # Imprime todos los clientes registrados en el sistema
        print(f"\n--- CLIENTES REGISTRADOS EN {self.nombre.upper()} ---")
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        for cliente in self.clientes:
            print(f"  - {cliente}")