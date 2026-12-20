# Archivo: modelos/cliente.py
# Define la clase Cliente que representa a una persona que visita el restaurante.

class Cliente:
    """Representa un cliente registrado en el restaurante."""

    def __init__(self, nombre, telefono):
        # Inicializa los atributos del cliente
        self.nombre = nombre
        self.telefono = telefono

    def __str__(self):
        # Devuelve una representación en texto del cliente
        return f"Cliente: {self.nombre} | Teléfono: {self.telefono}"
