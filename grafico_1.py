import tkinter as tk
from tkinter import messagebox  # Para mostrar mensajes emergentes

def registrar():
    nombre = entry_nombre.get().strip()
    edad = entry_edad.get().strip()

    if nombre and edad:
        # Mostrar mensaje de éxito
        messagebox.showinfo("Registro", "Registro Exitoso")

        # Limpiar los campos
        entry_nombre.delete(0, tk.END)
        entry_edad.delete(0, tk.END)
    else:
        # Advertencia si no se llenan los campos
        messagebox.showwarning("Advertencia", "Debes llenar todos los campos")

ventana = tk.Tk() #se crea la ventana
ventana.title("Formulario de Registro") #titulo de la ventana
ventana.geometry("350x250") #tamaño de ventana
ventana.resizable(False,False) #bloquea cambiar el tamaño de la ventana

label_nombre = tk.Label(ventana, text="Nombre:")
label_nombre.pack(pady=(20, 5)) #añade espacio vertical

entry_nombre = tk.Entry(ventana, width=50)
entry_nombre.pack()

entry_edad = tk.Label(ventana, text="Edad:")
entry_edad.pack(pady=(10, 5))

entry_edad = tk.Entry(ventana, width=5)
entry_edad.pack()

boton_enviar = tk.Button(ventana, text="Registrar", command=registrar)
boton_enviar.pack(pady=20)

ventana.mainloop() #aparece la ventana de forma infinita o hasta que el usuario la quite