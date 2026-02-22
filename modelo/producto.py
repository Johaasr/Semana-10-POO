class Producto:
    def __init__(self, id, nombre, cantidad, precio):
        self.id = id
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def __str__(self):
        return f"{self.id},{self.nombre},{self.cantidad},{self.precio}"

    @staticmethod
    def desde_linea(linea):
        """
        Convierte una línea del archivo en un objeto Producto.
        Maneja posibles errores de formato.
        """
        try:
            id, nombre, cantidad, precio = linea.strip().split(",")
            return Producto(id, nombre, int(cantidad), float(precio))
        except ValueError:
            print("Invalido línea corrupta en el archivo:", linea)
            return None