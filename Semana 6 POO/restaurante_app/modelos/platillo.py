from .producto import Producto

class Platillo(Producto):
    def __init__(self, nombre, precio, disponibilidad, tipo, tiempo_prep):
        Producto.__init__(self, nombre, precio, disponibilidad)
        self.tipo = tipo
        self.tiempo_prep = tiempo_prep

    def mostrar_informacion(self):
        texto = "PLATILLO: "
        texto = texto + "Nombre:" + self._Producto__nombre
        texto = texto + " | Precio: $" + str(self.obtener_precio())
        texto = texto + " | Tipo: " + self.tipo
        texto = texto + " | Tiempo: " + str(self.tiempo_prep) + " min"
        return texto