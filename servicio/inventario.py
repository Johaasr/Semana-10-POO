import os
from modelo.producto import Producto


class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = []
        self.cargar_desde_archivo()

    def cargar_desde_archivo(self):
        """
        Carga los productos desde el archivo.
        Si el archivo no existe, lo crea.
        """
        try:
            if not os.path.exists(self.archivo):
                open(self.archivo, "w").close()
                print("Archivo de inventario creado.")

            with open(self.archivo, "r") as f:
                for linea in f:
                    producto = Producto.desde_linea(linea)
                    if producto:
                        self.productos.append(producto)

            print("Inventario cargado correctamente.")

        except PermissionError:
            print(" Error: No tienes permisos para leer el archivo.")

    def guardar_en_archivo(self):
        """
        Guarda todos los productos actuales en el archivo.
        """
        try:
            with open(self.archivo, "w") as f:
                for p in self.productos:
                    f.write(str(p) + "\n")
            print("Archivo actualizado correctamente.")

        except PermissionError:
            print("Error: No tienes permisos para escribir en el archivo.")

    def añadir_producto(self, producto):
        for p in self.productos:
            if p.id == producto.id:
                print("El producto ya existe.")
                return
        self.productos.append(producto)
        self.guardar_en_archivo()
        print("Producto añadido exitosamente.")

    def eliminar_producto(self, id):
        for p in self.productos:
            if p.id == id:
                self.productos.remove(p)
                self.guardar_en_archivo()
                print("Producto eliminado correctamente.")
                return
        print("Producto no encontrado.")

    def actualizar_producto(self, id, nueva_cantidad=None, nuevo_precio=None):
        for p in self.productos:
            if p.id == id:
                if nueva_cantidad is not None:
                    p.cantidad = nueva_cantidad
                if nuevo_precio is not None:
                    p.precio = nuevo_precio
                self.guardar_en_archivo()
                print("Producto actualizado correctamente.")
                return
        print("Producto no encontrado.")

    def buscar_producto(self, nombre):
        encontrados = [
            p for p in self.productos
            if nombre.lower() in p.nombre.lower()
        ]

        if encontrados:
            for p in encontrados:
                print(f"ID: {p.id} | Nombre: {p.nombre} | Cantidad: {p.cantidad} | Precio: ${p.precio}")
        else:
            print("No se encontraron productos.")

    def mostrar_inventario(self):
        if not self.productos:
            print("El inventario está vacío.")
        else:
            for p in self.productos:
                print(f"ID: {p.id} | Nombre: {p.nombre} | Cantidad: {p.cantidad} | Precio: ${p.precio}")