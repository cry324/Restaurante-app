# Archivo: main.py
# Punto de entrada principal del sistema de gestión de restaurante.

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # 1. Crear el servicio principal (Restaurante)
    mi_restaurante = Restaurante("Sabor Ecuatoriano")

    # 2. Crear objetos de la clase Producto
    plato1 = Producto("Encebollado", "Plato fuerte", 3.50)
    plato2 = Producto("Guatita", "Plato fuerte", 4.00)
    bebida1 = Producto("Jugo de naranja", "Bebida", 1.50)

    # Agregar los productos al restaurante
    mi_restaurante.agregar_producto(plato1)
    mi_restaurante.agregar_producto(plato2)
    mi_restaurante.agregar_producto(bebida1)

    # 3. Crear objetos de la clase Cliente
    cliente1 = Cliente("Carlos Pérez", "0991234567")
    cliente2 = Cliente("Ana Gómez", "0987654321")

    # Registrar los clientes en el restaurante
    mi_restaurante.registrar_cliente(cliente1)
    mi_restaurante.registrar_cliente(cliente2)

    # 4. Mostrar la información organizada en consola
    mi_restaurante.mostrar_productos()
    mi_restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()
