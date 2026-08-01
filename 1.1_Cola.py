import tkinter as tk
from tkinter import messagebox

cola = []

def agregar():
    nombre = entry_nombre.get()
    if nombre.strip() == "":
        messagebox.showwarning("Advertencia", "Debes ingresar un nombre")
    else:
        cola.append(nombre)
        entry_nombre.delete(0, tk.END)
        actualizar_lista()
        messagebox.showinfo("Éxito", f"{nombre} agregado correctamente")

def atender():
    if len(cola) == 0:
        messagebox.showwarning("Cola vacía", "No existen personas por atender")
    else:
        persona = cola.pop(0)
        actualizar_lista()
        messagebox.showinfo("Atendiendo", f"Atendiendo a: {persona}")

def mostrar():
    if len(cola) == 0:
        messagebox.showwarning("Cola vacía", "No existen personas por atender")
    else:
        actualizar_lista()

def siguiente():
    if len(cola) == 0:
        messagebox.showwarning("Cola vacía", "No existen personas por atender")
    else:
        messagebox.showinfo("Siguiente", f"Siguiente persona en la cola es: {cola[0]}")

def actualizar_lista():
    listbox.delete(0, tk.END)
    for i, persona in enumerate(cola, start=1):
        listbox.insert(tk.END, f"{i}. {persona}")

# Ventana principal
ventana = tk.Tk()
ventana.title("Gestión de Cola")
ventana.geometry("400x300")

# Entrada de nombre
tk.Label(ventana, text="Nombre:").pack(pady=5)
entry_nombre = tk.Entry(ventana)
entry_nombre.pack(pady=5)

# Botones
tk.Button(ventana, text="Agregar", command=agregar).pack(pady=5)
tk.Button(ventana, text="Atender", command=atender).pack(pady=5)
tk.Button(ventana, text="Mostrar Cola", command=mostrar).pack(pady=5)
tk.Button(ventana, text="Ver Siguiente", command=siguiente).pack(pady=5)

# Listbox para mostrar la cola
listbox = tk.Listbox(ventana, width=40, height=10)
listbox.pack(pady=10)

# Botón salir
tk.Button(ventana, text="Salir", command=ventana.quit).pack(pady=5)

ventana.mainloop()
