import tkinter as tk
from tkinter import messagebox


def calcular_descuento():
    try:
        precio = float(entry_precio.get().strip())
        porcentaje = float(entry_descuento.get().strip())
    except ValueError:
        messagebox.showerror(
            "Error de formato",
            "Por favor, introduce valores numéricos válidos.",
        )
        return

    if precio < 0:
        messagebox.showwarning("Valor inválido", "El precio no puede ser negativo.")
        entry_precio.focus()
        return

    if porcentaje < 0 or porcentaje > 100:
        messagebox.showwarning(
            "Valor inválido",
            "El porcentaje de descuento debe estar entre 0 y 100.",
        )
        entry_descuento.focus()
        return

    monto_descuento = precio * (porcentaje / 100)
    total = precio - monto_descuento

    resultado_texto = (
        f"Precio original: ${precio:.2f}\n"
        f"Descuento ({porcentaje:.1f}%): -${monto_descuento:.2f}\n"
        f"Total a pagar: ${total:.2f}"
    )
    label_resultado.config(text=resultado_texto)


def limpiar_campos():
    entry_precio.delete(0, tk.END)
    entry_descuento.delete(0, tk.END)
    label_resultado.config(text="")
    entry_precio.focus()



ventana = tk.Tk()
ventana.title("Calculadora de Descuentos")
ventana.geometry("400x320")
ventana.resizable(False, False)


tk.Label(ventana, text="Precio del producto:", font=("Arial", 10)).pack(pady=(20, 3))
entry_precio = tk.Entry(ventana, font=("Arial", 11), width=25)
entry_precio.pack(pady=3)
entry_precio.focus()


tk.Label(ventana, text="Porcentaje de descuento (%):", font=("Arial", 10)).pack(pady=(10, 3))
entry_descuento = tk.Entry(ventana, font=("Arial", 11), width=25)
entry_descuento.pack(pady=3)


frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=15)

boton_calcular = tk.Button(
    frame_botones,
    text="Calcular",
    font=("Arial", 10),
    width=12,
    command=calcular_descuento,
)
boton_calcular.pack(side=tk.LEFT, padx=5)

boton_limpiar = tk.Button(
    frame_botones,
    text="Limpiar",
    font=("Arial", 10),
    width=12,
    command=limpiar_campos,
)
boton_limpiar.pack(side=tk.LEFT, padx=5)

label_resultado = tk.Label(
    ventana,
    text="",
    font=("Arial", 11, "bold"),
    fg="#2a10f3",
    justify=tk.LEFT,
)
label_resultado.pack(pady=10)

ventana.mainloop()