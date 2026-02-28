import tkinter as tk
from tkinter import messagebox
import re
import csv

def EnteroValido(valor):
    try:
        edad = int(valor)
        return 0 < edad < 120
    except ValueError:
        return False

def DecimalValido(valor):
    try:
        estatura = float(valor)
        return 0.5 <= estatura <= 2.5
    except ValueError:
        return False

def TelefonoValido(valor):
    return (valor.isdigit() and len(valor) == 10 
            and not valor.startswith("0") 
            and valor != valor[0]*10)

def TextoValido(valor):
    return (bool(re.match("^[a-zA-Z\\s]+$", valor)) 
            and 2 <= len(valor.strip()) <= 50)

def GeneroValido(valor):
    return valor in [1, 2, 3]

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
    genero = {1:"Masculino", 2:"Femenino", 3:"No Definido"}.get(rbSeleccionGenero.get(), "")

    if not nombres or not apellidos or not edad or not tel or not estatura:
        messagebox.showerror("Error", "Todos los campos son obligatorios")
        return

    errores = []
    if not EnteroValido(edad): errores.append("Edad invalida (0-120)")
    if not DecimalValido(estatura): errores.append("Estatura invalida (0.5-2.5 m)")
    if not TelefonoValido(tel): errores.append("Telefono invalido (10 digitos, no repetidos)")
    if not TextoValido(nombres): errores.append("Nombre invalido (solo letras, 2-50 caracteres)")
    if not TextoValido(apellidos): errores.append("Apellidos invalidos (solo letras, 2-50 caracteres)")
    if not GeneroValido(rbSeleccionGenero.get()): errores.append("Debe seleccionar un genero")

    if errores:
        messagebox.showerror("Errores en el formulario", "\n".join(errores))
        return

    datos = [nombres, apellidos, edad, tel, estatura, genero]
    with open("DatosRegistro.csv", "a", newline="", encoding="utf-8-sig") as archivo:
        writer = csv.writer(archivo)
        writer.writerow(datos)

    messagebox.showinfo("Informacion", "Datos guardados correctamente")
    borrar()
    messagebox.showinfo("Informacion", 
    "Datos guardados correctamente\n\n"
    f"Nombre: {nombres}\n"
    f"Apellidos: {apellidos}\n"
    f"Edad: {edad}\n"
    f"Telefono: {tel}\n"
    f"Estatura: {estatura}\n"
    f"Genero: {genero}")
ventana = tk.Tk()
ventana.configure(bg="pink")
ventana.geometry("350x550")
ventana.title("Actividad 04 - Formulario de Registro Vr. 002")

rbSeleccionGenero = tk.IntVar()

tk.Label(ventana, text="Nombre : ", font=("Segoe UI",14,"bold")).pack(padx=10, pady=8)
tbNombre = tk.Entry(ventana, width=35, justify="center")
tbNombre.pack()

tk.Label(ventana, text="Apellidos : ", font=("Segoe UI",14,"bold")).pack(padx=10, pady=8)
tbApellidos = tk.Entry(ventana, width=35, justify="center")
tbApellidos.pack()

tk.Label(ventana, text="Edad : ", font=("Segoe UI",14,"bold")).pack(padx=10, pady=8)
tbEdad = tk.Entry(ventana, width=10, justify="center")
tbEdad.pack()

tk.Label(ventana, text="Estatura (m): ", font=("Segoe UI",14,"bold")).pack(padx=10, pady=8)
tbEstatura = tk.Entry(ventana, width=15, justify="center")
tbEstatura.pack()

tk.Label(ventana, text="Telefono : ", font=("Segoe UI",14,"bold")).pack(padx=10, pady=8)
tbTelefono = tk.Entry(ventana, width=35, justify="center")
tbTelefono.pack()

gb = tk.LabelFrame(ventana, text="Seleccione un Genero : ", padx=10, pady=8)
gb.pack(padx=10, pady=8)

rbMasculino = tk.Radiobutton(gb, text="Masculino", value=1, variable=rbSeleccionGenero)
rbMasculino.grid(column=1,row=1)
rbFemenino = tk.Radiobutton(gb, text="Femenino", value=2, variable=rbSeleccionGenero)
rbFemenino.grid(column=2,row=1)
rbNoDefinido = tk.Radiobutton(gb, text="No Definido", value=3, variable=rbSeleccionGenero)
rbNoDefinido.grid(column=3,row=1)

gb2 = tk.LabelFrame(ventana, text="")
gb2.pack(padx=10, pady=8)

btnGuardar = tk.Button(gb2, text="Guardar", width=10, padx=10, pady=8, command=guardar)
btnGuardar.grid(column=1, row=1)

btnBorrar = tk.Button(gb2, text="Borrar", width=10, padx=10, pady=8, command=borrar)
btnBorrar.grid(column=2, row=1)

ventana.mainloop()