pila = []

def mostrar_menu():
    print("\nSimulador de pilas")
    print("1. Push (Insertar)")
    print("2. Pop (Retirar elemento del top)")
    print("3. Peek (Ver elemento de la cima)")
    print("4. Mostrar la pila")
    print("5. Salir del programa")

def push():
    valor = input("Dame un valor para la pila: ").strip()
    if valor:
        pila.append(valor)
        print("Dato insertado con éxito!")
    else:
        print("No puedes dejar espacios vacíos.")  

def pop():
    if pila:
        elemento_eliminado = pila.pop()
        print(f"El elemento eliminado es: {elemento_eliminado}")
    else:
        print("Pila vacía....")

def peek():
    if pila:
        print(f"El elemento de la cima es: {pila[-1]}")
    else:
        print("La pila está vacía, no hay elementos a mostrar.")

def mostrar():
    if pila:
        print("===== Estado actual de la pila =====")
        for i, elemento in enumerate(reversed(pila)):
            if i == 0:
                print(f"Top     -> [{elemento}] ")
            else:
                print(f"         -> [{elemento}] ")
    else:
        print("---- Pila vacía ----")

while True:  # Ctrl + C para forzar salida
    mostrar_menu()
    opcion = input("Seleccione una opción del menú [1-5]: ").strip()

    if opcion == "1":
        push() 
    elif opcion == "2":
        pop()
    elif opcion == "3":
        peek()
    elif opcion == "4":
        mostrar()
    elif opcion == "5":
        print("Saliendo del sistema...")
        break
    else:
        print("Opción no válida, intenta de nuevo.")


