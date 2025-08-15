'''

Cada grupo debe desarrollar un programa en Python que simule el sistema de gestión de inventarios utilizando archivos de texto. El archivo de inventario será un archivo llamado inventario.txt, y el sistema debe cumplir con las siguientes funcionalidades:

    Apertura de archivo en modo lectura: Leer todo el inventario.
    Apertura de archivo en modo escritura: Escribir datos de nuevos productos.
    Apertura de archivo en modo "append": Agregar productos sin eliminar los datos existentes.
    Apertura de archivo en modo lectura y escritura: Modificar y consultar productos existentes en el inventario.
    Obtener atributos del archivo: Ver información sobre el archivo como el tamaño y la fecha de última modificación.
    Leer un producto específico: Buscar por nombre o ID y mostrar los detalles del producto.
    Modificar el nombre de un producto: Cambiar el nombre de un artículo en el inventario.
    Eliminar un producto: Eliminar un producto del inventario.
    Cerrar archivos: Asegurarse de cerrar correctamente el archivo después de cada operación.

Contenido del archivo a utilizar:
Camiseta Azul, 15 USD, 50 unidades, M
Pantalón Negro, 25 USD, 30 unidades, L
Chaqueta Roja, 40 USD, 20 unidades, S
Zapatillas Deportivas, 60 USD, 10 unidades, 42
Gorra Blanca, 10 USD, 100 unidades, Talla Única
'''

import os
import shutil
from datetime import datetime
import time

class Producto:
    def __init__(self, id, nombre, precio, cantidad, talla):
        self.id = id
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
        self.talla = talla

    
    def __str__(self):
        return f"Nombre: {self.nombre}, Precio: {self.precio}, Cantidad: {self.cantidad}, Talla: {self.talla}"

class Inventario:
    
    def __init__(self, archivo):
        self.archivo= archivo

        
    
    def revisar_inventario(self): #Consultar el inventario completo.
        try:
            with open(self.archivo, 'r') as f:
                content= f.read().strip()
                if content:
                    print('--- Inventario ---')
                    print(content)

        except FileNotFoundError:
            print('[Error] Archivo de inventario no encontrado.')



    def agregar_productos(self): #Agregar productos al inventario.
        print("Agregar producto. Ingresar los siguientes datos: \n")
        nombre = input("Nombre: ")
        precio = input("Precio: ")
        cantidad = input("Cantidad:")
        talla = input("Talla:")
        with open (self.archivo, "a") as f:
            
            f.write(f"\n{nombre}, {precio}, {cantidad}, {talla}")
            print("Producto agregado.")

    def ver_producto(self): #Leer los datos de un producto específico.
        
        buscar = input("¿Que producto quieres buscar?")
        with open(self.archivo, 'r') as f:
            for cont in f:
                if buscar.lower() in cont.lower():
                    print("archivo encontrado")
                    print(cont)
                
    
    def modificar_producto(self): #Modificar los datos de un producto ya existente.
        nombre= input("¿Que producto quieres modificar?: ")
        nuevo_producto = input("Ingrese los nuevos datos del producto (Nombre, Precio, Cantidad, Talla): ")

        try:
            with open(self.archivo, "r+", encoding="utf-8") as f:
                lineas = f.readlines()
                f.seek(0)
                f.truncate()

                modificado = False
                for linea in lineas:
                    if nombre.lower() in linea.lower():
                        f.write(str(nuevo_producto) + "\n")
                        modificado = True
                    else:
                        f.write(linea)

                if modificado:
                    print(f"[OK] Producto '{nombre}' modificado.")
                else:
                    print("[No encontrado] No se modificó nada.")
        except FileNotFoundError:
            print("[Error] Archivo de inventario no encontrado.")

    def eliminar_producto(self): #Eliminar productos del inventario.
        #inventario = leer_todo_inventario()
        buscar = input("¿Que producto quieres eliminar?")
        
        with open(self.archivo, 'r+') as f:
            inventario = f
            print(type(inventario))
            for cont in f:
                if buscar.lower() in cont.lower():
                    print("archivo encontrado")
                    print(cont) #esto no esta funcionando todavia
                    
                else:
                    nuevo_inventario = cont
                    with open (self.archivo, "w") as f:
                        f.write("\n".join(nuevo_inventario))
                        print("Producto eliminado.")    

    #Crear backups de los datos de inventario.
    def backup_inventario(self, archivo_backup):
        if os.path.exists(self.archivo):
            shutil.copy(self.archivo, archivo_backup)
            print(f"[OK] Backup creado en '{archivo_backup}'")
        else:
            print("[Error] No se encontró el archivo de inventario.")
    
    def info_archivo(self):
        """Mostrar información del archivo"""
        if os.path.exists(self.archivo):
            tamaño = os.path.getsize(self.archivo)
            ultima_mod = datetime.fromtimestamp(os.path.getmtime(self.archivo))
            print(f"Tamaño: {tamaño} bytes")
            print(f"Última modificación: {ultima_mod}")
        else:
            print("[Error] No se encontró el archivo de inventario.")


#---------------------------
#      Menú principal
#---------------------------
def menu():
    inventario = Inventario("inventario.txt")

    while True:
        print("\n--- MENÚ INVENTARIO ---")
        print("1. Ver inventario")
        print("2. Agregar producto")
        print("3. Buscar producto")
        print("4. Modificar producto")
        print("5. Eliminar producto")
        print("6. Crear backup")
        print("7. Ver información del archivo")
        print("0. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            inventario.revisar_inventario()
            time.sleep(5)
        elif opcion == "2":
            inventario.agregar_producto()
            time.sleep(2)
        elif opcion == "3":
            inventario.ver_producto()
            time.sleep(5)
        elif opcion == "4":
            inventario.modificar_producto()
            time.sleep(2)
        elif opcion == "5":
            inventario.eliminar_producto()
            time.sleep(2)
        elif opcion == "6":
            inventario.backup_inventario("inventario_backup.txt")
            time.sleep(2)
        elif opcion == "7":
            inventario.info_archivo()
            time.sleep(5)
        elif opcion == "0":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    menu()
