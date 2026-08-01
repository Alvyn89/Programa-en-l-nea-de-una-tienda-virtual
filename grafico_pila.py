import tkinter as tk
from tkinter import messagebox

class AppPila:
    def __init__(self, root):
        self.root = root
        self.root.title("Estructura de Datos: Pilas")
        self.root.geometry("600x400")
        
        # Nuestra pila (lista en Python)
        self.pila = []

        # ==========================================
        # 1. CREACIÓN DE LOS FRAMES (Las 3 áreas)
        # ==========================================
        
        # Frame Superior (Arriba)
        self.frame_superior = tk.Frame(root, bg="#4A90E2", height=70)
        self.frame_superior.pack(side=tk.TOP, fill=tk.X)
        self.frame_superior.pack_propagate(False) # Evita que el frame se encoja
        
        # Frame Izquierdo
        self.frame_izquierdo = tk.Frame(root, bg="#2C3E50", width=150)
        self.frame_izquierdo.pack(side=tk.LEFT, fill=tk.Y)
        self.frame_izquierdo.pack_propagate(False)
        
        # Frame Central
        self.frame_central = tk.Frame(root, bg="#ECF0F1")
        self.frame_central.pack(side=tk.LEFT, expand=True, fill=tk.BOTH)

        # ==========================================
        # 2. CONTENIDO: PARTE SUPERIOR
        # ==========================================
        tk.Label(self.frame_superior, 
                 text="PILAS (STACKS)", 
                 font=("Helvetica", 24, "bold"), 
                 bg="#4A90E2", 
                 fg="white").pack(pady=15)

        # ==========================================
        # 3. CONTENIDO: PARTE CENTRAL (Acciones)
        # ==========================================
        # Se define antes que los botones para que las funciones puedan usar estos elementos
        
        tk.Label(self.frame_central, text="Valor a insertar (Para Push):", bg="#ECF0F1", font=("Arial", 11)).pack(pady=(20, 5))
        
        self.entrada_valor = tk.Entry(self.frame_central, font=("Arial", 12), width=20)
        self.entrada_valor.pack(pady=5)

        # Etiqueta para mostrar mensajes de estado (Ej: "Elemento eliminado")
        self.lbl_mensaje = tk.Label(self.frame_central, text="", bg="#ECF0F1", font=("Arial", 11, "bold"))
        self.lbl_mensaje.pack(pady=10)

        # Listbox para visualizar gráficamente la pila
        self.lista_vista = tk.Listbox(self.frame_central, height=10, width=30, font=("Courier", 12), justify=tk.CENTER)
        self.lista_vista.pack(pady=10)

        # ==========================================
        # 4. CONTENIDO: PARTE IZQUIERDA (Menú)
        # ==========================================
        estilo_btn = {"font": ("Arial", 12, "bold"), "bg": "#34495E", "fg": "white", "bd": 0, "pady": 5}

        tk.Button(self.frame_izquierdo, text="Push", command=self.accion_push, **estilo_btn).pack(fill=tk.X, padx=10, pady=(20, 10))
        tk.Button(self.frame_izquierdo, text="Pop", command=self.accion_pop, **estilo_btn).pack(fill=tk.X, padx=10, pady=10)
        tk.Button(self.frame_izquierdo, text="Peek", command=self.accion_peek, **estilo_btn).pack(fill=tk.X, padx=10, pady=10)
        tk.Button(self.frame_izquierdo, text="Mostrar Pila", command=self.accion_mostrar, **estilo_btn).pack(fill=tk.X, padx=10, pady=10)


    # ==========================================
    # LÓGICA DE LA PILA
    # ==========================================
    def accion_push(self):
        valor = self.entrada_valor.get()
        if valor.strip(): # Si no está vacío
            self.pila.append(valor)
            self.lbl_mensaje.config(text=f"'{valor}' agregado al tope.", fg="#27AE60")
            self.entrada_valor.delete(0, tk.END)
            self.accion_mostrar() # Actualizamos la vista
        else:
            messagebox.showwarning("Atención", "Escribe un valor para hacer Push.")

    def accion_pop(self):
        if len(self.pila) > 0:
            valor_eliminado = self.pila.pop()
            self.lbl_mensaje.config(text=f"'{valor_eliminado}' eliminado (Pop).", fg="#E74C3C")
            self.accion_mostrar()
        else:
            messagebox.showerror("Error", "Desbordamiento negativo (Underflow): La pila está vacía.")

    def accion_peek(self):
        if len(self.pila) > 0:
            tope = self.pila[-1]
            self.lbl_mensaje.config(text=f"Elemento en el tope (Peek): '{tope}'", fg="#2980B9")
        else:
            messagebox.showinfo("Info", "La pila está vacía.")

    def accion_mostrar(self):
        # Limpiamos el cuadro de lista
        self.lista_vista.delete(0, tk.END)
        # Mostramos la pila al revés, para que el último ingresado se vea "arriba"
        for elemento in reversed(self.pila):
            self.lista_vista.insert(tk.END, f"[ {elemento} ]")

# --- Bloque principal ---
if __name__ == "__main__":
    ventana_principal = tk.Tk()
    app = AppPila(ventana_principal)
    ventana_principal.mainloop()