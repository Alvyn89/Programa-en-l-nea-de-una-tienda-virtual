class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.izquierda = None
        self.derecha = None

class ArbolBinario:
    def __init__(self):
        self.raiz = None

    def insertar(self, dato):
        self.raiz = self._insertar(self.raiz, dato)

    def _insertar(self, nodo, dato):
        if nodo is None:
            return Nodo(dato)
        if dato < nodo.dato:
            nodo.izquierda = self._insertar(nodo.izquierda, dato)
        elif dato > nodo.dato:
            nodo.derecha = self._insertar(nodo.derecha, dato)
        return nodo

    # Recorridos
    def preorden(self, nodo):
        if nodo:
            print(nodo.dato, end=" ")
            self.preorden(nodo.izquierda)
            self.preorden(nodo.derecha)

    def enorden(self, nodo):
        if nodo:
            self.enorden(nodo.izquierda)
            print(nodo.dato, end=" ")
            self.enorden(nodo.derecha)

    def postorden(self, nodo):
        if nodo:
            self.postorden(nodo.izquierda)
            self.postorden(nodo.derecha)
            print(nodo.dato, end=" ")

# Programa Principal
arbol = ArbolBinario()

while True:
    print("\n----MENÚ----")
    print("1. Insertar Nodo")
    print("2. Recorrido en Preorden")
    print("3. Recorrido en Enorden")
    print("4. Recorrido en Postorden")
    print("5. Salir")
    opcion = input("Dame tu opción: ")

    if opcion == "1":
        num = int(input("Dame un número: "))
        arbol.insertar(num)
    elif opcion == "2":
        print("\nPreorden:")
        arbol.preorden(arbol.raiz)
        print()
    elif opcion == "3":
        print("\nEnorden:")
        arbol.enorden(arbol.raiz)
        print()
    elif opcion == "4":
        print("\nPostorden:")
        arbol.postorden(arbol.raiz)
        print()
    elif opcion == "5":
        print("Programa Terminado")
        break
