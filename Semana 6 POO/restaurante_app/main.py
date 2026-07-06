from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

print("Creando productos...")

plato1 = Platillo("Hamburguesa", 5.75, True, "Comida Rápida", 10)
plato2 = Platillo("Ensalada César", 4.50, True, "Vegetariano", 5)
bebida1 = Bebida("Gaseosa", 1.25, True, 500, False)
bebida2 = Bebida("Cerveza", 2.50, True, 330, True)

mi_restaurante = Restaurante("El Saborcito")

mi_restaurante.agregar_producto(plato1)
mi_restaurante.agregar_producto(plato2)
mi_restaurante.agregar_producto(bebida1)
mi_restaurante.agregar_producto(bebida2)

print(" ")
print("Cambiando precio de la hamburguesa...")
plato1.cambiar_precio(6.50)

print(" ")
mi_restaurante.mostrar_menu()