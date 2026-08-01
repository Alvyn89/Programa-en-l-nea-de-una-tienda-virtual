import os

def mensaje1():
    print("Menu de opciones de lista")

def menu():
    print("\n++++ Menu de Opciones ++++")
    print("1. Insertar")
    print("2. Borrar")
    print("3. Mostrar")
    print("4. Ordenar Lista")
    print("5. Contador Lista")
    print("6. Salir")

def insertar():
    nombreAlumno = input("Dame el nombre del alumno que deseas agregar: ")
    alumnos.append(nombreAlumno)
    print("Datos insertados correctamente....")

def borrar():
    nombreEliminar = input("Dame el nombre del alumno que deseas eliminar: ")
    opcion=input(f"Deseas eliminar a: {nombreEliminar} ¿es correcto? Si[1]/No[2]")
    if opcion=="1":
        alumnos.remove(nombreEliminar)
        print("Dato eliminado de la estructura.......")
    else:
        print("Dato no eliminado.")

def lista():
    print("Lista de alumnos inscritos")
    print(alumnos)

def ordenar():
    alumnos.sort()

def contar():
    print("Cantidad de alumnos en la lista:", len(alumnos))

def salir():
    print("SALIENDO")
    exit()

alumnos = ["Janet", "Sadami", "Cristian", "Albina"]
os.system("cls")
while True:
    menu()
    opcion = input("Dame una Opcion [1-6]: ").strip() #convierte un dato a cadena 
    if opcion == "1": #comparo con el dato obtenido en el menu
        mensaje1()
        insertar()

    elif opcion=="2":
        mensaje1()
        borrar()
    
    elif opcion=="3":
        mensaje1()
        lista()

    elif opcion=="4":
        lista()
        print("Lista Ordenada")
        ordenar()
        lista()

    elif opcion=="5":
        contar()

    elif opcion=="6":
        salir() 

