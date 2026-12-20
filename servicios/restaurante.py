# Archivo: servicios/restaurante.py
# Define la clase Restaurante que gestiona los productos y clientes.

class Restaurante:
    """Administra las operaciones principales del restaurante."""

    def __init__(self, nombre):
        # Nombre del restaurante y listas para almacenar productos y clientes
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        """Agrega un objeto Producto al menú del restaurante."""
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        """Agrega un objeto Cliente al registro del restaurante."""
        self.clientes.append(cliente)

    def mostrar_productos(self):
        """Muestra todos los productos registrados."""
        print(f"\n=== Menú de {self.nombre} ===")
        for producto in self.productos:
            print(f"- {producto}")

    def mostrar_clientes(self):
        """Muestra todos los clientes registrados."""
        print(f"\n=== Clientes registrados en {self.nombre} ===")
        for cliente in self.clientes:
            print(f"- {cliente}")
