
alumnos = ["Sadami", "Cristian", "Janet", "Albina"]


calificaciones = {}


for alumno in alumnos:
    nota = float(input(f"Ingrese la calificación de {alumno}: "))
    calificaciones[alumno] = nota


max_alumno = max(calificaciones, key=calificaciones.get)
min_alumno = min(calificaciones, key=calificaciones.get)

print("\n===== Resultados =====")
print("Calificaciones registradas:", calificaciones)
print(f"La calificación más alta es {calificaciones[max_alumno]} de {max_alumno}")
print(f"La calificación más baja es {calificaciones[min_alumno]} de {min_alumno}")
