import tkinter as tk
from tkinter import messagebox
import os

def borrar():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    rbSeleccionGenero.set(0)

def guardar():
    nombres = tbNombre.get().strip()
    apellidos = tbApellidos.get().strip()
    edad = tbEdad.get().strip()
    tel = tbTelefono.get().strip()
    estatura = tbEstatura.get().strip()
    genero = ""

    # Validaciones
    if not nombres or not apellidos:
        messagebox.showerror("Error", "Los campos Nombre y Apellidos son obligatorios.")
        return
    if not edad.isdigit():
        messagebox.showerror("Error", "La edad debe ser un numero valido.")
        return
    try:
        float(estatura)
    except ValueError:
        messagebox.showerror("Error", "La estatura debe ser un numero valido.")
        return
    if tel and not tel.isdigit():
        messagebox.showerror("Error", "El telefono debe contener solo numeros.")
        return

    if rbSeleccionGenero.get() == 1:
        genero = "Masculino"
    elif rbSeleccionGenero.get() == 2:
        genero = "Femenino"
    elif rbSeleccionGenero.get() == 3:
        genero = "No Definido"
    else:
        messagebox.showerror("Error", "Debe seleccionar un genero.")
        return

    datos = (
        f"Nombre : {nombres}\n"
        f"Apellidos : {apellidos}\n"
        f"Edad : {edad}\n"
        f"Telefono : {tel}\n"
        f"Estatura : {estatura}\n"
        f"Genero : {genero}"
    )

    try:
        ruta = os.path.join(os.path.expanduser("~"), "Documents", "Datos3SN_13Fb26.txt")
        with open(ruta, "a", encoding="utf-8") as archivo:
            archivo.write(datos + "\n\n")
        messagebox.showinfo("Informacion", "Datos guardados correctamente:\n" + datos)
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo guardar el archivo: {e}")

# Configuracion de la ventana
ventana = tk.Tk()
ventana.configure(bg="pink")
ventana.geometry("350x550")
ventana.title("Actividad 04 - Formulario de Registro Vr. 004")

rbSeleccionGenero = tk.IntVar()

# Campos
tk.Label(ventana, text="Nombre : ", font=("Segoe UI", 14, "bold")).pack(padx=10, pady=8)
tbNombre = tk.Entry(ventana, width=35, justify="center")
tbNombre.pack()

tk.Label(ventana, text="Apellidos : ", font=("Segoe UI", 14, "bold")).pack(padx=10, pady=8)
tbApellidos = tk.Entry(ventana, width=35, justify="center")
tbApellidos.pack()

tk.Label(ventana, text="Edad : ", font=("Segoe UI", 14, "bold")).pack(padx=10, pady=8)
tbEdad = tk.Entry(ventana, width=10, justify="center")
tbEdad.pack()

tk.Label(ventana, text="Estatura : ", font=("Segoe UI", 14, "bold")).pack(padx=10, pady=15)
tbEstatura = tk.Entry(ventana, width=15, justify="center")
tbEstatura.pack()

tk.Label(ventana, text="Telefono : ", font=("Segoe UI", 14, "bold")).pack(padx=10, pady=8)
tbTelefono = tk.Entry(ventana, width=35, justify="center")
tbTelefono.pack()

# Genero
gb = tk.LabelFrame(ventana, text="Seleccione un Genero : ", padx=10, pady=8)
gb.pack(padx=10, pady=8)
rbMasculino = tk.Radiobutton(gb, text="Masculino", value=1, variable=rbSeleccionGenero)
rbMasculino.grid(column=1, row=1)
rbFemenino = tk.Radiobutton(gb, text="Femenino", value=2, variable=rbSeleccionGenero)
rbFemenino.grid(column=2, row=1)
rbNoDefinido = tk.Radiobutton(gb, text="No Definido", value=3, variable=rbSeleccionGenero)
rbNoDefinido.grid(column=3, row=1)

# Botones
gb2 = tk.LabelFrame(ventana, text="")
gb2.pack(padx=10, pady=8)
btnGuardar = tk.Button(gb2, text="Guardar", width=10, padx=10, pady=8, command=guardar)
btnGuardar.grid(column=1, row=1)
btnBorrar = tk.Button(gb2, text="Borrar", width=10, padx=10, pady=8, command=borrar)
btnBorrar.grid(column=2, row=1)     
ventana.mainloop()

