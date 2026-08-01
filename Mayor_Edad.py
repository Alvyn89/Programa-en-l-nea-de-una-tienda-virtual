import tkinter as tk
from tkinter import messagebox

def verificar_edad():
    nombre = entry_nombre.get().strip()
    edad = entry_edad.get().strip()

    if not nombre or not edad:
        messagebox.showwarning("Advertencia", "Debes ingresar nombre y edad.")
        return
    
    if not edad.isdigit():
        messagebox.showerror("Error", "La edad debe ser un número.")
        return

    edad = int(edad)
    if edad >= 18:
        lbl_resultado.config(text=f"{nombre} es Mayor de Edad", fg="green")
    else:
        lbl_resultado.config(text=f"{nombre} es Menor de Edad", fg="red")

def limpiar():
    entry_nombre.delete(0, tk.END)
    entry_edad.delete(0, tk.END)
    lbl_resultado.config(text="")

def salir():
    ventana.destroy()

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Formulario de Edad")
ventana.geometry("350x220")
ventana.resizable(False, False)

# --- Nombre ---
tk.Label(ventana, text="Nombre:").grid(row=0, column=0, padx=10, pady=10, sticky="w")
entry_nombre = tk.Entry(ventana, width=20)
entry_nombre.grid(row=0, column=1, padx=10, pady=10)

# --- Edad ---
tk.Label(ventana, text="Edad:").grid(row=1, column=0, padx=10, pady=10, sticky="w")
entry_edad = tk.Entry(ventana, width=5)
entry_edad.grid(row=1, column=1, padx=10, pady=10, sticky="w")

# --- Botones ---
btn_verificar = tk.Button(ventana, text="Verificar Edad", command=verificar_edad)
btn_verificar.grid(row=2, column=0, padx=10, pady=20)

btn_limpiar = tk.Button(ventana, text="Limpiar", command=limpiar)
btn_limpiar.grid(row=2, column=1, padx=10, pady=20, sticky="w")

btn_salir = tk.Button(ventana, text="Salir", command=salir)
btn_salir.grid(row=2, column=1, padx=10, pady=20, sticky="e")

# --- Etiqueta para mostrar resultado ---
lbl_resultado = tk.Label(ventana, text="", font=("Arial", 12))
lbl_resultado.grid(row=3, column=0, columnspan=2, pady=10)

ventana.mainloop()
