from pathlib import Path
import csv

RUTA_ARCHIVO = Path("inventario.csv")
# Encabezados de las columnas del CSV
ENCABEZADOS = ["Nombre", "Precio", "Cantidad", "Talla"]

def agregar_producto(nombre, precio, cantidad, talla):
    with open(RUTA_ARCHIVO, "a", newline="", encoding="utf-8") as archivo:
        escritor_csv = csv.writer(archivo)
        escritor_csv.writerow([nombre, precio, cantidad, talla])

def mostrar_inventario():
    print("\nMostrando inventario:")
    print("="*30)
    try:
        with open(RUTA_ARCHIVO, 'r', encoding='utf-8') as archivo:
            lector = csv.reader(archivo)
            encabezados = next(lector)
            print(f"Encabezados: {encabezados}")
            print("Datos:")
            for fila in lector:
                print(fila)


    except FileNotFoundError:
        print("El archivo 'bicicletas_nuevo.csv' no existe.")
    except Exception as e:
        print(f"Ocurrió un error al leer el archivo: {e}")

def buscar_producto():
    pass

def editar_producto():
    pass

def inicializar_archivo(ruta_dinamica: Path, campos: list):
    with open(ruta_dinamica, 'w', newline='', encoding='utf-8') as archivo:
        writer = csv.DictWriter(archivo, fieldnames=campos)  # Definir el objeto DictWriter
        writer.writeheader() # Escribimos la cabecera del archivo
        print("Archivo inicializado")


if __name__ == "__main__":
    
    inicializar_archivo(RUTA_ARCHIVO, ENCABEZADOS)
    agregar_producto("camiseta", 90, 3, "Talla M")
    mostrar_inventario()
