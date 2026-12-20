# Archivo: modelos/producto.py
# Define la clase Producto que representa un plato o bebida del restaurante.

class Producto:
    """Representa un producto disponible en el menú del restaurante."""

    def __init__(self, nombre, categoria, precio):
        # Inicializa los atributos del producto
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def __str__(self):
        # Devuelve una representación en texto del producto
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f}"
