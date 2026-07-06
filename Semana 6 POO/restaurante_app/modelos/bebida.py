from .producto import Producto

class Bebida(Producto):
    def __init__(self, nombre, precio, disponibilidad, tamaño, es_alcoholica):
        Producto.__init__(self, nombre, precio, disponibilidad)
        self.tamaño = tamaño
        self.es_alcoholica = es_alcoholica
 
    def mostrar_informacion(self):
        texto = "BEBIDA: "
        texto = texto + "Nombre: " + self._Producto__nombre
        texto = texto + " | Precio: $" + str(self.obtener_precio())
        texto = texto + " | Tamaño: " + str(self.tamaño) + "ml"
        texto = texto + " | Alcohol: " + str(self.es_alcoholica)
        return texto