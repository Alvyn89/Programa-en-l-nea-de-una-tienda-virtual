import json

def guardar_datos(datos):
    try:
        with open("progreso.json", "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo)
            print("Datos guardados correctamente...")
    except IOError:
        print("ERROR: No se puede escribir en el disco (permiso denegado o disco lleno)")

def crear_datos():
    usuario = input("Dame el usuario a guardar: ")
    nivel = int(input("Dame el nivel del jugador: "))
    puntaje = float(input("Dame el puntaje del jugador: "))

    datos = {
        "usuario": usuario,
        "nivel": nivel,
        "puntos": puntaje
    }
    guardar_datos(datos)

def leer_datos():
    try:
        with open("progreso.json", "r", encoding="utf-8") as archivo:
            datos_cargados = json.load(archivo)
            print("Archivo cargado con éxito")
            print("Información del archivo:")
            print(datos_cargados)
    except FileNotFoundError:
        print("El archivo progreso.json no existe...")
    except json.JSONDecodeError:
        print("El archivo existe pero no se puede leer o está dañado")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

def mostrar_menu():
    print("\n===== Menú de Opciones =====")
    print("1. Crear y guardar información")
    print("2. Leer información y mostrar")
    print("3. Salir")

while True:
    mostrar_menu()
    opcion = input("Seleccione una opción [1-3]: ").strip()

    if opcion == "1":
        crear_datos()
    elif opcion == "2":
        leer_datos()
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida, intente de nuevo.")
