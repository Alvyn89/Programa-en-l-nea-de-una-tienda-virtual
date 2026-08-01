import tkinter as tk
from tkinter import messagebox

def registro():
    nombre = entry_nombre.get()
    edad = entry_edad.get()
    print(f"Nombre: {nombre}, Edad: {edad}")

    if  nombre == "" or edad == "":
        messagebox.showerror("Error", "Ingresa todos los datos.")
        messagebox.showwarning("Advertencia", "Debes llenar todos los campos.")
        messagebox.showinfo("Aviso", "Ingresa los Datos")
    else:
        print(f"Nombre registrado: {nombre}")
        print(f"Edad registrada: {edad}")
        messagebox.showinfo("Exito", "Datos Registrados Correctamente")

        entry_nombre.delete(0, tk.END)
        entry_edad.delete(0, tk.END)

ventana = tk.Tk()
ventana.title("Formulario de Registro")
ventana.geometry("400x200")
ventana.minsize(550,380) 
ventana.maxsize(650,480)
ventana.configure(bg="#104327")

label_nombre = tk.Label(ventana, text="Nombre:", bg="lightblue")
label_nombre.pack(pady=5)
entry_nombre = tk.Entry(ventana)
entry_nombre.pack(pady=5)

label_edad = tk.Label(ventana, text="Edad:", bg="lightblue")
label_edad.pack(pady=5)
entry_edad = tk.Entry(ventana)
entry_edad.pack(pady=5)

btn_registro = tk.Button(ventana, text="Registro", command=registro)
btn_registro.pack(pady=10)

ventana.mainloop()
