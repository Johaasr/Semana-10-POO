from modelo.producto import Producto
from servicio.inventario import Inventario


def mostrar_menu():
    print("\nSISTEMA DE INVENTARIO ")
    print("1. Añadir producto")
    print("2. Eliminar producto")
    print("3. Actualizar producto")
    print("4. Buscar producto")
    print("5. Mostrar inventario")
    print("6. Salir")


def main():
    inventario = Inventario()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":
                id = input("Ingrese ID: ")
                nombre = input("Ingrese nombre: ")
                cantidad = int(input("Ingrese cantidad: "))
                precio = float(input("Ingrese precio: "))
                producto = Producto(id, nombre, cantidad, precio)
                inventario.añadir_producto(producto)

            elif opcion == "2":
                id = input("Ingrese ID del producto a eliminar: ")
                inventario.eliminar_producto(id)

            elif opcion == "3":
                id = input("Ingrese ID del producto a actualizar: ")
                cantidad = input("Nueva cantidad (dejar vacío si no desea cambiar): ")
                precio = input("Nuevo precio (dejar vacío si no desea cambiar): ")

                nueva_cantidad = int(cantidad) if cantidad else None
                nuevo_precio = float(precio) if precio else None

                inventario.actualizar_producto(id, nueva_cantidad, nuevo_precio)

            elif opcion == "4":
                nombre = input("Ingrese nombre a buscar: ")
                inventario.buscar_producto(nombre)

            elif opcion == "5":
                inventario.mostrar_inventario()

            elif opcion == "6":
                print("Saliendo del sistema...")
                break

            else:
                print("Opción inválida.")

        except ValueError:
            print("Error: Ingresaste un valor numérico inválido.")


if __name__ == "__main__":
    main()