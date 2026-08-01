cola=[]

def agregar():
    nombre=input("Dame el valor a ingresar en la cola: ")
    cola.append(nombre)
    print("Valor ingresado correctamente")

def atender():
    if len(cola)==0:
        print("No existen personas por Atender")
    else:
        persona=cola.pop(0) 
        print(f"Atendiendo a : {persona}")

def mostrar():
    if len(cola)==0:
        print("No existen personas por Atender")
    else:
        print("====Personas por Atender====")
        for persona in cola:
            print(persona)

def siguiente():
    if len(cola)==0:
        print("No existen personas por Atender")
    else:
        persona=cola.pop(0) 
        print(f"Siguiente persona en la cola es : {cola[0]}")

opcion=0
while True:
    print("\n - - - C O L A S - - - ")
    print("1. Agregar personas")
    print("2. Atender personas")
    print("3. Mostrar cola")
    print("4. Ver Siguiente")
    print("5. Salir")
    opcion=int(input("Dame la opcion [1-5]: " ))
    if opcion == 1:
        agregar()
    elif opcion == 2:
        atender()
    elif opcion == 3:
        mostrar()
    elif opcion == 4:
        siguiente()
    elif opcion == 5:
        print(" Programa Finalizado. . . ")
        break
    else:
        print("Opcion no valida. . . ")