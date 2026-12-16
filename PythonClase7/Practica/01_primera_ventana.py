import tkinter as tk
from tkinter import messagebox

def obetener_nombre():
    ...


ventana = tk.Tk()
ventana.title("Formulario de saludo")
ventana.geometry("400x250")

tk.Label(
    ventana,
    text="Nombre:"
).grid(
    row=0,
    column=0
)

nombre = tk.Entry(
    ventana,
    width=50
).grid(
    row=0,
    column=1
)


ventana.mainloop()