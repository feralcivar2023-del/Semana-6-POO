class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.lista_productos = []

    def agregar_producto(self, producto):
        self.lista_productos = self.lista_productos + [producto]
        print("Producto agregado.")

    def mostrar_menu(self):
        print("========================================")
        print("                MENU                   ")
        print("          " + self.nombre)
        print("========================================")
        
        for i in range(len(self.lista_productos)):
            print(self.lista_productos[i].mostrar_informacion())
            
        print("========================================")