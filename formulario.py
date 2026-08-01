import tkinter as tk
from tkinter import messagebox

def registrar():
    nombre = entry_nombre.get().strip()
    apellido = entry_apellido.get().strip()
    edad = entry_edad.get().strip()

    if not nombre or not apellido or not edad:
        messagebox.showwarning("Advertencia", "Debes ingresar nombre, apellido y edad.")
    elif not edad.isdigit():
        messagebox.showerror("Error", "La edad debe ser un número.")
    else:
        messagebox.showinfo("Registro exitoso", f"Usuario registrado:\n{nombre} {apellido}, Edad: {edad}")

def limpiar():
    entry_nombre.delete(0, tk.END)
    entry_apellido.delete(0, tk.END)
    entry_edad.delete(0, tk.END)

def salir():
    ventana.destroy()

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Registro de Usuario")
ventana.geometry("350x200")
ventana.resizable(False, False)

# --- Nombre ---
label_nombre = tk.Label(ventana, text="Nombre:")
label_nombre.grid(row=0, column=0, padx=10, pady=10, sticky="w")

entry_nombre = tk.Entry(ventana, width=25)
entry_nombre.grid(row=0, column=1, padx=10, pady=10)

# --- Apellido ---
label_apellido = tk.Label(ventana, text="Apellido:")
label_apellido.grid(row=1, column=0, padx=10, pady=10, sticky="w")

entry_apellido = tk.Entry(ventana, width=25)
entry_apellido.grid(row=1, column=1, padx=10, pady=10)

# --- Edad ---
label_edad = tk.Label(ventana, text="Edad:")
label_edad.grid(row=2, column=0, padx=10, pady=10, sticky="w")

entry_edad = tk.Entry(ventana, width=5)
entry_edad.grid(row=2, column=1, padx=10, pady=10, sticky="w")

# --- Botones ---
btn_registrar = tk.Button(ventana, text="Registrar", command=registrar)
btn_registrar.grid(row=3, column=0, padx=10, pady=20)

btn_limpiar = tk.Button(ventana, text="Limpiar", command=limpiar)
btn_limpiar.grid(row=3, column=1, padx=10, pady=20, sticky="w")

btn_salir = tk.Button(ventana, text="Salir", command=salir)
btn_salir.grid(row=3, column=1, padx=10, pady=20, sticky="e")

ventana.mainloop()
