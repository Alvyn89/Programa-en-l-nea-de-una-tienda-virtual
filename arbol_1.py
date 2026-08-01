class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

def insertar (raiz,valor):
    if raiz is None:
        return Nodo(valor)
    if valor <raiz.valor:
        raiz.izquierda=insertar(raiz.izquierda,valor)
    else:
        raiz.derecha=insertar(raiz.derecha,valor)
    return raiz

def mostran_en_orden(raiz):
    if raiz is not None:
        mostran_en_orden(raiz.izquierda)
        print(raiz.valor, end= " ")
        mostran_en_orden(raiz.derecha)

if __name__ =="__main__":
    raiz_arbol=None
    print("-----Cargando datos desde el archivo alumnos.txt-----")
    try:
        with open("alumno.txt") as archivo:
            for linea in archivo:
                calificacion=int(linea.strip())
                raiz_arbol=insertar(raiz_arbol,calificacion)
        print("¡arbol contruido con exito desde archivo!")
        print("Calificaciones ordenadas automaticamente ABB")
        mostran_en_orden(raiz_arbol)
        print()
    except FileNotFoundError:
        print("Error: El archivo alumnos.txt no existe... crealo primero")
