alumnos = []

def agregar_alumno(nombre, matricula, promedio):
    alumno = {
        "nombre": nombre,
        "matricula": matricula,
        "promedio": promedio
    }
    alumnos.append(alumno)

def mostrar_alumnos():
    for alumno in alumnos:
        print(f"Nombre: {alumno['nombre']}, Matrícula: {alumno['matricula']}, Promedio: {alumno['promedio']}")

print(" Bienvenido al sistema de gestión de alumnos ")
print("1. Agregar alumno")
print("2. Mostrar alumnos")
print("3. Salir")

opcion = input("Seleccione una opción: ")

if opcion == "1":
    nombre=input("Ingrese el nombre del alumno: ")
    matricula=input("Ingrese la matrícula del alumno: ")
    promedio=float(input("Ingrese el promedio del alumno: "))
    agregar_alumno(nombre, matricula, promedio)

if opcion == "1":
    nombre=input("Ingrese el nombre del alumno: ")
    matricula=input("Ingrese la matrícula del alumno: ")
    promedio=float(input("Ingrese el promedio del alumno: "))
    agregar_alumno(nombre, matricula, promedio)

elif opcion == "2":
    mostrar_alumnos()

elif opcion == "3":
    print("Saliendo del sistema...")    

#agregar_alumno("Juan", "2021001", 8.5)
#agregar_alumno("María", "2021002", 9.0)
#agregar_alumno("Carlos", "2021003", 7.5)

#mostrar_alumnos()

