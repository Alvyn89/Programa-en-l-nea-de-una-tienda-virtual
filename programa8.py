numeros = [4, 8, 15, 16, 23, 42]

buscado = int(input("Qué valor deseas buscar: ")) 

if buscado in numeros:
    print("Encontrado")
    print("En la posición:", numeros.index(buscado))
else:
    print("No encontrado")
    opcion = input("¿Quieres agregarlo a la lista? (Si/No): ").strip().lower()
    if opcion == "s":
        numeros.append(buscado)
        print("Número agregado correctamente.")
        print("Lista actualizada:", numeros)
    else:
        print("No se agregó el número.")

print("\nLista de números actual:") #muestra la lista final de numeros
print(numeros)
