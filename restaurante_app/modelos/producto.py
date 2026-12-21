class Producto:
    """Modelo que representa un producto (plato o bebida) del restaurante."""

    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float):
        # Constructor con los atributos básicos del producto
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def __str__(self) -> str:
        # Representación legible en texto del objeto Producto
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - ${self.precio:.2f}"