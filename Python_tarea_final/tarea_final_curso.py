
import tkinter as tk
from tkinter import messagebox


# ==========================================
# DATOS DE LA LISTA DE DICCIONARIO
# ==========================================

registrados = [
    {"nombre": "Ana", "edad": 25, "calificacion": 95},
    {"nombre": "Maria", "edad": 66, "calificacion": 76},
    {"nombre": "Pablo", "edad": 43, "calificacion": 90}
]

def posicionar_sobre_principal(hija, padre, ancho, alto):
    """
        Posicionar la ventana hija sobre la ventana padre dependiendo de donde se posiciona 
        la ventana padre 
    """
    padre.update_idletasks()
    hija.transient(padre)
    hija.geometry(f"{ancho}x{alto}")
    hija.update_idletasks()

    px, py = padre.winfo_rootx(), padre.winfo_rooty()
    pw, ph = padre.winfo_width(), padre.winfo_height()

    x = px + (pw - ancho) // 2
    y = py + (ph - alto) // 2

    hija.geometry(f"{ancho}x{alto}+{x}+{y}")
    hija.lift()
    hija.focus_force()

# ==========================================
# OPTION 1: REGISTRAR ESTUDIANTES
# ==========================================

def registrar_estudiante():
    """
    La opcion 1: Registrar a un estudiante 

    Args:
        Nombre: el nombre del estudiante 
        Edad: la edad del estudiante en forma numerica
        Calificacion: la calificacion del estudiante de 0 a 100

    Returns:
        Mostrar los datos en un label una vez ingresados correctamente
    """

    # CREAR LA VENTANA HIJA
    ventana_hija = tk.Toplevel(ventana)
    ventana_hija.title("Registrar estudiante")
    posicionar_sobre_principal(ventana_hija, ventana, 400, 400)
    
    def guardar():
        """
        Guardar en memoria en una lista de diccionario los datos del estudiante.

        Args:
            Validar las restricciones requerida y brindar una advertencia si se cumple una de las validaciones

        Returns:
            El estudiante se ha registrado y ya se encuentra en la lista del diccionario
        """
        nombre = entry_nombre.get().strip().title()

        if not nombre:
            messagebox.showwarning(
                "Campo vacio",
                "Debe introducir el nombre.",
                parent=ventana_hija
            )
            entry_nombre.focus()
            return

        existe = any(
            estudiante["nombre"].casefold() == nombre.casefold()
            for estudiante in registrados
        )

        if existe:
            messagebox.showwarning(
                "Duplicado",
                f"El estudiante {nombre} ya existe.",
                parent=ventana_hija
            )
            entry_nombre.focus()
            return

        try:
            edad = int(entry_edad.get().strip())
            calificacion = float(entry_calificacion.get().strip())

        except ValueError:
            messagebox.showerror(
                "Datos invalidos",
                "La edad debe ser un entero y la calificacion un numero.",
                parent=ventana_hija
            )
            return

        if edad < 0:
            messagebox.showwarning(
                "Edad invalida",
                "La edad no puede ser negativa.",
                parent=ventana_hija
            )
            return

        if not 0 <= calificacion <= 100:
            messagebox.showwarning(
                "Calificacion invalida",
                "La calificacion debe estar entre 0 y 100.",
                parent=ventana_hija
            )
            return

        registrados.append({
            "nombre": nombre,
            "edad": edad,
            "calificacion": calificacion
        })

        messagebox.showinfo(
            "Registro exitoso",
            "Estudiante guardado correctamente.",
            parent=ventana_hija
        )

        label_resultado.config(
            text=f"Registrado:\n Nombre: {nombre}\n Edad: {edad}\n Calificacion: {calificacion}"
        )

        entry_nombre.delete(0, tk.END)
        entry_edad.delete(0, tk.END)
        entry_calificacion.delete(0, tk.END)

    # LABEL DE ENCABEZADO
    tk.Label(ventana_hija, text="REGISTRO DE ESTUDIANTE", font=("Arial", 14, "bold")).pack(pady=15)

    # LABEL Y ENTRY DE NOMBRE
    tk.Label(ventana_hija, text="Nombre:").pack()
    entry_nombre = tk.Entry(ventana_hija)
    entry_nombre.pack(pady=5)

    # LABEL Y ENTRY DE EDAD
    tk.Label(ventana_hija, text="Edad:").pack()
    entry_edad = tk.Entry(ventana_hija)
    entry_edad.pack(pady=5)

    # LABEL Y ENTRY DE CALIFICACION
    tk.Label(ventana_hija, text="Calificacion:").pack()
    entry_calificacion = tk.Entry(ventana_hija)
    entry_calificacion.pack(pady=5)

    # LABEL PARA MOSTRAR EL RESULTADO
    label_resultado = tk.Label(ventana_hija, text="")
    label_resultado.pack(pady=10)

    
    # BOTON DE GUARDAR ESTUDIANTE
    tk.Button(ventana_hija, text="Guardar", command=guardar).pack(pady=10)

    # BOTON DE CERRAR LA VENTANTA HIJA
    tk.Button(ventana_hija, text="Cerrar", command=ventana_hija.destroy).pack(pady=5)


# ==========================================
#  OPTION 2: MOSTRAR TODOS LOS ESTUDIANTES
# ==========================================

def mostrar_estudiantes():
    """
    Mostrar todos los estudiante que se encuentre en la lista de diccionario.

    Args:
        Recorrer la lista del diccionario con un for y validar si la misma no se encuentre vacia

    Returns:
        Mostrar todos los estudiantes registrados en un contenedor de texto
    """
    
    # CREAR LA VENTANA HIJA
    ventana_hija = tk.Toplevel(ventana)
    ventana_hija.title("Lista de estudiantes")
    posicionar_sobre_principal(ventana_hija, ventana, 400, 400)
    
    # LABEL DE ENCABEZADO
    tk.Label(ventana_hija, text="ESTUDIANTES REGISTRADOS", font=("Arial", 14, "bold")).pack(pady=15)

    # TEXT DONDE MUESTRA A TODOS LOS REGISTRO
    texto = tk.Text(ventana_hija, width=45, height=15, font=("Times New Roman", 12))
    texto.pack(padx=10, pady=10)

    if not registrados:

        texto.insert(tk.END, "No hay estudiantes registrados.")

    else:

        for estudiante in registrados:

            informacion = (
                f"Nombre: {estudiante['nombre']}\n"
                f"Edad: {estudiante['edad']}\n"
                f"Calificacion: {estudiante['calificacion']}\n"
                f"{'-' * 35}\n"
            )

            texto.insert(tk.END, informacion)

    texto.config(state="disabled")

    tk.Button(ventana_hija, text="Cerrar", command=ventana_hija.destroy).pack(pady=10)


# ==========================================
# OPTION 3: CALCULAR EL PROMEDIO 
# ==========================================

def calcular_promedio():
    """
    Calcular el promedio de las calificaciones de los estudiantes.

    Args:
        Obtener las calificaciones de la lista de diccionario
        Sumar todas las calificaciones y obtener el promedio
        Validar si la lista de diccionario no se encuentra vacia

    Returns:
        Mostrar el promedio en un label resultado
    """

    # CREAR LA VENTANA HIJA
    ventana_hija = tk.Toplevel(ventana)
    ventana_hija.title("Promedio general")
    posicionar_sobre_principal(ventana_hija, ventana, 400, 400)

    if not registrados:

        resultado = "No hay estudiantes registrados."

    else:

        suma = sum(
            estudiante["calificacion"]
            for estudiante in registrados
        )

        promedio = suma / len(registrados)

        resultado = f"Promedio general: {promedio:.2f}"

    # LABEL DE ENCABEZADO
    tk.Label(ventana_hija, text="PROMEDIO GENERAL", font=("Arial", 14, "bold")).pack(pady=20)

    # LABEL DONDE SE MUESTRA EL PROMEDIO 
    tk.Label(ventana_hija,text=resultado,font=("Arial", 12)).pack(pady=20)

    # BOTON DE CERRAR LA VENTANA HIJA
    tk.Button(ventana_hija, text="Cerrar", command=ventana_hija.destroy).pack(pady=10)


# ==========================================
# 5. OPTION 4: BUSCAR A UN ESTUDIANTE
# ==========================================

def buscar_estudiante():
    """
    Buscar un estudiante por su nombre.

    Args:
        Nombre: el nombre del estudiante no importa si lo escribe todo en mayusculas o en minusculas

    Returns:
        Mostrar el estudiante encontrado en el label
    """
    # CREAR LA VENTANA HIJA
    ventana_hija = tk.Toplevel(ventana)
    ventana_hija.title("Buscar estudiante")
    posicionar_sobre_principal(ventana_hija, ventana, 400, 400)
    
    def buscar():
        """
        Buscar en memoria el nombre ingresado.

        Args:
            Recorrer la lista de diccionario para encontrar el nombre del estudiante y sus otros datos
            Validar si el nombre ingresado se encuentra en la lista de diccionario 

        Returns:
            El estudiante encontrado
        """
        nombre = entry_nombre.get().strip()

        if not nombre:
            messagebox.showwarning(
                "Aviso",
                "Debe introducir un nombre.",
                parent=ventana_hija
            )
            return

        for estudiante in registrados:

            if nombre.casefold() == estudiante["nombre"].casefold():

                resultado = (
                    f"Estudiante encontrado:\n\n"
                    f"Nombre: {estudiante['nombre']}\n"
                    f"Edad: {estudiante['edad']}\n"
                    f"Calificacion: {estudiante['calificacion']}"
                )

                entry_nombre.delete(0, tk.END)
                label_resultado.config(text=resultado)
                return

        messagebox.showerror(
            "No encontrado",
            f"El estudiante {nombre} no esta registrado.",
            parent=ventana_hija
        )

        label_resultado.config(text="")

    # LABEL DE ENCABEZADO
    tk.Label(ventana_hija, text="BUSCAR ESTUDIANTE", font=("Arial", 14, "bold")).pack(pady=15)

    # LABEL DE INDICACION
    tk.Label(ventana_hija,text="Ingrese el nombre del estudiante:").pack()

    # ENTRY DE INGRESAR EL NOMBRE A BUSCAR
    entry_nombre = tk.Entry(ventana_hija)
    entry_nombre.pack(pady=10)

    # LABEL DONDE SE MUESTRA EL RESULTADO
    label_resultado = tk.Label(ventana_hija, text="", justify="left")
    label_resultado.pack(pady=15)

    
    # BOTON DE BUSCAR
    tk.Button(ventana_hija, text="Buscar", command=buscar).pack(pady=5)

    # BOTON DE CERRAR LA VENTANA HIJA
    tk.Button(ventana_hija, text="Cerrar", command=ventana_hija.destroy).pack(pady=5)


# ==========================================
# MAIN MENU
# ==========================================

def menu_principal():
    """
    Menu principal del sistema.

    Args:
        Mostrar todas las opciones y validar cual opcion has elegidos

    Returns:
        Ejecutar una ventana MDI una vez elegido una de las opciones
    """
    opcion = entry_elegir_opcion.get().strip()

    if opcion == "1":
        registrar_estudiante()

    elif opcion == "2":
        mostrar_estudiantes()

    elif opcion == "3":
        calcular_promedio()

    elif opcion == "4":
        buscar_estudiante()

    elif opcion == "5":

        respuesta = messagebox.askyesno(
            "Salir",
            "¿Desea cerrar el sistema?",
            parent=ventana
        )

        if respuesta:
            ventana.destroy()

    else:

        messagebox.showerror(
            "Error",
            "Seleccione una opcion valida (1-5).",
            parent=ventana
        )

    entry_elegir_opcion.delete(0, tk.END)


# ==========================================
# VENTANA DEL MAIN
# ==========================================

# CREAR VENTANA PRINCIPAL
ventana = tk.Tk()
ventana.title("SISTEMA DE REGISTRO")
ventana.geometry("500x550")

# LABEL DEL ENCABEZADO
tk.Label(ventana, text="SISTEMA DE REGISTRO", font=("Arial", 16, "bold"),fg=("#08164B")).pack(pady=20)

opciones = [
    "1. Registrar estudiante",
    "2. Mostrar estudiantes",
    "3. Consultar promedio general",
    "4. Buscar estudiante",
    "5. Salir"
]

for opcion in opciones:

    tk.Label(ventana, text=opcion, font=("Times New Roman", 13), fg=("#11156E")).pack(pady=8)

# LABEL DE INDICACION 
tk.Label(ventana, text="Seleccione una opcion:", font=("Arial", 12),fg=("#2915AC")).pack(pady=15)

# ENTRY DE INGRESAR UNA OPCION
entry_elegir_opcion = tk.Entry(ventana, font=("Arial", 13), justify="center")
entry_elegir_opcion.pack(pady=5)

# BOTON DE ACEPTAR
tk.Button(ventana, text="ACEPTAR", font=("Arial", 12, "bold"), command=menu_principal).pack(pady=15)

# Permitir seleccionar una opcion presionando ENTER
entry_elegir_opcion.bind(
    "<Return>",
    lambda evento: menu_principal()
)

ventana.mainloop()
