class Producto:
    def __init__(self, nombre, precio, disponibilidad):
        self.__nombre = nombre
        self.__precio = precio
        self.disponibilidad = disponibilidad

    def obtener_precio(self):
        return self.__precio

    def cambiar_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
            print("Precio actualizado correctamente.")
        else:
            print("Error: El precio no puede ser negativo.")

    def mostrar_informacion(self):
        return "Nombre: " + self._nombre + " | Precio: $" + str(self._precio) + " | Disponible: " + str(self.disponibilidad)