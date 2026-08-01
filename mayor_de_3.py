import tkinter as tk
from tkinter import messagebox

def encontrar_mayor():
    try:
        # Obtener los valores de los campos
        num1 = float(entry_num1.get().strip())
        num2 = float(entry_num2.get().strip())
        num3 = float(entry_num3.get().strip())

        # Calcular el mayor
        mayor = max(num1, num2, num3)

        # Mostrar resultado en etiqueta
        lbl_resultado.config(text=f"El mayor es: {mayor}")
    except ValueError:
        messagebox.showwarning("Advertencia", "Debes ingresar tres números válidos.")

def limpiar():
    entry_num1.delete(0, tk.END)
    entry_num2.delete(0, tk.END)
    entry_num3.delete(0, tk.END)
    lbl_resultado.config(text="")  # limpiar la etiqueta

def salir():
    ventana.destroy()

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Mayor de Tres Números")
ventana.geometry("350x220")
ventana.resizable(False, False)

# --- Número 1 ---
tk.Label(ventana, text="Número 1:").grid(row=0, column=0, padx=10, pady=10, sticky="w")
entry_num1 = tk.Entry(ventana, width=15)
entry_num1.grid(row=0, column=1, padx=10, pady=10)

# --- Número 2 ---
tk.Label(ventana, text="Número 2:").grid(row=1, column=0, padx=10, pady=10, sticky="w")
entry_num2 = tk.Entry(ventana, width=15)
entry_num2.grid(row=1, column=1, padx=10, pady=10)

# --- Número 3 ---
tk.Label(ventana, text="Número 3:").grid(row=2, column=0, padx=10, pady=10, sticky="w")
entry_num3 = tk.Entry(ventana, width=15)
entry_num3.grid(row=2, column=1, padx=10, pady=10)

# --- Botones ---
btn_mayor = tk.Button(ventana, text="Encontrar Mayor", command=encontrar_mayor)
btn_mayor.grid(row=3, column=0, padx=10, pady=20)

btn_limpiar = tk.Button(ventana, text="Limpiar", command=limpiar)
btn_limpiar.grid(row=3, column=1, padx=10, pady=20, sticky="w")

btn_salir = tk.Button(ventana, text="Salir", command=salir)
btn_salir.grid(row=3, column=1, padx=10, pady=20, sticky="e")

# --- Etiqueta para mostrar resultado ---
lbl_resultado = tk.Label(ventana, text="", font=("Arial", 12), fg="blue")
lbl_resultado.grid(row=4, column=0, columnspan=2, pady=10)

ventana.mainloop()
