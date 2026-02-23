import os


# -----------------------------
# Clase Producto
# -----------------------------
class Producto:
    def __init__(self, nombre, cantidad, precio):
        self.nombre = nombre
        self.cantidad = int(cantidad)
        self.precio = float(precio)

    def __str__(self):
        return f"{self.nombre} | Cantidad: {self.cantidad} | Precio: ${self.precio:.2f}"


# -----------------------------
# Clase Inventario
# -----------------------------
class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = []
        self.cargar_desde_archivo()

    # -----------------------------
    # Cargar productos desde archivo
    # -----------------------------
    def cargar_desde_archivo(self):
        try:
            if not os.path.exists(self.archivo):
                open(self.archivo, "w").close()  # Crear archivo si no existe
                return

            with open(self.archivo, "r") as file:
                for linea in file:
                    try:
                        nombre, cantidad, precio = linea.strip().split(",")
                        self.productos.append(Producto(nombre, cantidad, precio))
                    except ValueError:
                        print(f"Línea corrupta ignorada: {linea.strip()}")

        except PermissionError:
            print("Error: No tienes permisos para leer el archivo.")
        except Exception as e:
            print("Error inesperado al cargar el archivo:", e)

    # -----------------------------
    # Guardar productos en archivo
    # -----------------------------
    def guardar_en_archivo(self):
        try:
            with open(self.archivo, "w") as file:
                for producto in self.productos:
                    file.write(f"{producto.nombre},{producto.cantidad},{producto.precio}\n")
            return True
        except PermissionError:
            print("Error: No tienes permisos para escribir en el archivo.")
            return False
        except Exception as e:
            print("Error inesperado al guardar:", e)
            return False

    # -----------------------------
    # Agregar producto
    # -----------------------------
    def agregar_producto(self, nombre, cantidad, precio):
        self.productos.append(Producto(nombre, cantidad, precio))
        if self.guardar_en_archivo():
            print("Producto agregado correctamente.")

    # -----------------------------
    # Actualizar producto
    # -----------------------------
    def actualizar_producto(self, nombre, nueva_cantidad):
        for producto in self.productos:
            if producto.nombre.lower() == nombre.lower():
                producto.cantidad = int(nueva_cantidad)
                if self.guardar_en_archivo():
                    print("Producto actualizado correctamente.")
                return
        print("Producto no encontrado.")

    # -----------------------------
    # Eliminar producto
    # -----------------------------
    def eliminar_producto(self, nombre):
        for producto in self.productos:
            if producto.nombre.lower() == nombre.lower():
                self.productos.remove(producto)
                if self.guardar_en_archivo():
                    print("Producto eliminado correctamente.")
                return
        print("Producto no encontrado.")

    # -----------------------------
    # Mostrar productos
    # -----------------------------
    def mostrar_productos(self):
        if not self.productos:
            print("El inventario está vacío.")
            return

        print("\n--- LISTA DE PRODUCTOS ---")
        for producto in self.productos:
            print(producto)


# -----------------------------
# Interfaz de Usuario
# -----------------------------
def menu():
    inventario = Inventario()

    while True:
        print("\n--- SISTEMA DE INVENTARIO ---")
        print("1. Agregar producto")
        print("2. Actualizar producto")
        print("3. Eliminar producto")
        print("4. Mostrar productos")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            cantidad = input("Cantidad: ")
            precio = input("Precio: ")
            inventario.agregar_producto(nombre, cantidad, precio)

        elif opcion == "2":
            nombre = input("Nombre del producto a actualizar: ")
            cantidad = input("Nueva cantidad: ")
            inventario.actualizar_producto(nombre, cantidad)

        elif opcion == "3":
            nombre = input("Nombre del producto a eliminar: ")
            inventario.eliminar_producto(nombre)

        elif opcion == "4":
            inventario.mostrar_productos()

        elif opcion == "5":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida.")


# Ejecutar programa
if __name__ == "__main__":
    menu()


