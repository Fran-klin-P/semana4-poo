class Cliente:
    """Modelo que representa a un cliente del restaurante."""

    def __init__(self, cedula: str, nombre: str, telefono: str):
        # Constructor con los datos de identificación del cliente
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono

    def __str__(self) -> str:
        # Representación legible en texto del objeto Cliente
        return f"{self.nombre} | C.I.: {self.cedula} | Tel: {self.telefono}"