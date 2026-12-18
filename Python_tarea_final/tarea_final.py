import tkinter as tk
from tkinter import messagebox

registrados = [
      {
          "nombre":"Ana",
          "edad":25,
          "calificacion":95
      },
      {
          "nombre":"Maria",
          "edad":66,
          "calificacion":76
      },
      {
           "nombre":"Pablo",
           "edad":43,
           "calificacion":90
      }
]


def menu_principal():
    
    ventana_secudaria = tk.Toplevel()
    ventana_secudaria.title("Secundario")
    ventana_secudaria.geometry("600x500")    

    while True:
        opcion = entry_elegir_opcion.get().strip()

        if opcion == "1":
            def registrar_estudiante():
                try:
                    nombre = entry_nombre.get().strip().lower()
                    edad = int(entry_edad.get().strip())
                    calificacion = int(entry_calificacion.get().strip())

  
                    existe = any(nombres["nombre"].lower() == nombre.lower() for nombres in registrados)
                    if nombre == "":
                        messagebox.showwarning("Campo vacio","El campo nombre no puede estar vacio")
                        entry_nombre.focus()
                        return
                    elif existe:
                        messagebox.showwarning("Duplicado",f"El nombre {nombre} ya existe")
                        entry_nombre.focus()
                        return
                    elif edad < 0:
                        messagebox.showwarning("Edad numerica","No puede ingresar numeros negatico")
                        entry_edad.focus()
                        return
                    elif calificacion < 0 or calificacion > 100:
                        messagebox.showwarning("Calificacion invalida","Solo puede ingresar numeros entre 0 a 100")
                        entry_calificacion.focus()
                        return
                    else:
                        messagebox.showinfo("Excelente","Se ha guardado correctamente")
                        registrados.append(
                            {
                                "nombre": nombre,
                                "edad": edad,
                                "calificacion": calificacion
                            }
                        )
                    entry_nombre.delete(0, tk.END)
                    entry_edad.delete(0, tk.END)
                    entry_calificacion.delete(0, tk.END)
                except UnboundLocalError:
                    messagebox.showerror("Error", "Debe introducir datos validos en los campos vacios")
                except ValueError:
                    messagebox.showerror("Aviso", "Solo puede ingresar datos validos")
    
                    texto_resultado = (
                        "REGISTRO DE ESTUDIANTE \n"
                        f"Nombre: {nombre}\n"
                        f"Edad: {edad}\n"
                        f"Calificacion: {calificacion}"
                    )
                label_resul.config(text=texto_resultado)


            marco_formulario = tk.Frame(ventana_secudaria, padx=15, pady=15)
            marco_formulario.pack(fill="both", expand=True)

            #label y entry de nombre
            label_nombre = tk.Label(marco_formulario, text="Nombre:")
            label_nombre.grid(row=0, column=0, padx=5, pady=5)
            entry_nombre = tk.Entry(marco_formulario)
            entry_nombre.grid(row=0, column=1, padx=5, pady=5)

            #label y entry de edad
            label_edad = tk.Label(marco_formulario, text="Edad:")
            label_edad.grid(row=1, column=0, padx=5, pady=5)
            entry_edad = tk.Entry(marco_formulario)
            entry_edad.grid(row=1, column=1, padx=5, pady=5)

            #label y entry de calificaciones
            label_calificacion = tk.Label(marco_formulario, text="Calificacion:")
            label_calificacion.grid(row=2, column=0, padx=5, pady=5)
            entry_calificacion = tk.Entry(marco_formulario)
            entry_calificacion.grid(row=2, column=1, padx=5, pady=5)

            tk.Button(marco_formulario, text="Guardar", command=registrar_estudiante).grid(row=3, column=0, pady=10)
            tk.Button(marco_formulario, text="Cancelar", command=ventana_secudaria.destroy()).grid(row=3, column=1, pady=10)

            #label de resultado
            label_resul = tk.Label(marco_formulario, text="")
            label_resul.grid(row=4, column=0,columnspan=2, pady=5)

        elif opcion == "2":
            
            def mostrar_estudiantes ():
                try:
                    if registrados is not None:
                        for estudiante in registrados:
                            mostrar = (f"Nombre: {estudiante["nombre"]}\n"
                                f"Edad: {estudiante["edad"]}\n"
                                f"Calificacion: {estudiante["calificacion"]}")
                        label_resul.config(text=mostrar)
                except UnboundLocalError:
                    messagebox.showerror("Error","La lista esta vacia")


            boton_resul = tk.Button(ventana_secudaria, text="Mostrar", command=mostrar_estudiantes)
            boton_resul.pack(padx=15, pady=15)
            boton_resul = tk.Button(ventana_secudaria, text="Cancelar", command=ventana_secudaria.destroy())
            boton_resul.pack(padx=15, pady=15)

            label_resul = tk.Label(ventana_secudaria)
            label_resul.pack(padx=15, pady=15)

        elif opcion == "3":
            
            def calcular_promedio(nota = 0):

                suma = sum(obtener["calificacion"] for obtener in nota)
                return suma / len(nota)

            def mostrar_promedio():
                try:
                    if registrados is not None:
                        promedio = calcular_promedio(registrados)
                        label_promedio.config(text=f"Promedio general: {promedio:.2f}")
                except ZeroDivisionError:
                    messagebox.showerror("Error","No hay estudiantes registrados")


            boton_promedio = tk.Button(ventana_secudaria,  text="Calcular", command=mostrar_promedio)
            boton_promedio.pack(padx=10, pady=10)
            boton_promedio = tk.Button(ventana_secudaria,  text="Cancelar", command=ventana_secudaria.destroy())
            boton_promedio.pack(padx=10, pady=10)

            label_promedio = tk.Label(ventana_secudaria, text="")
            label_promedio.pack(padx=15, pady=15)

        elif opcion == "4":

            def buscar():
                nombre = entry_nombre.get().strip().lower()
                try:
                    for estudiante in registrados:
                        if nombre == estudiante["nombre"].lower():
                            mostrar = (f"Encontrado: \n Nombre {estudiante["nombre"]}\n Edad: {estudiante["edad"]}\n Calificacion: {estudiante["calificacion"]}")
                            label_resul.config(text=mostrar)
                            entry_nombre.delete(0, tk.END)
                            return
                        else:
                            messagebox.showerror("Error",f"El estudiante {nombre} no esta registrado")
                except ValueError:
                    messagebox.showwarning("Error","busca a un estudiante")

            label_nombre = tk.Label(ventana_secudaria, text="Busca un estudiante por su nombre")
            label_nombre.pack(padx=15, pady=15)

            entry_nombre = tk.Entry(ventana_secudaria)
            entry_nombre.pack(padx=15, pady=15)

            boton_buscar = tk.Button(ventana_secudaria, text="Buscar", command=buscar)
            boton_buscar.pack(padx=15, pady=15)
            boton_buscar = tk.Button(ventana_secudaria, text="Cancelar", command=ventana_secudaria.destroy())
            boton_buscar.pack(padx=15, pady=15)

            label_resul = tk.Label(ventana_secudaria, text="")
            label_resul.pack(padx=15,pady=15)

        elif opcion == "5":
            messagebox.showinfo("Aviso","Esta sesion se cerrara")
            ventana.destroy()
            return

        else:
            messagebox.showerror("Error", "La opcion es incorrecta")
            return
        

ventana = tk.Tk()
ventana.title("TAREA FINAL")
ventana.geometry("600x700")

label_encabezado = tk.Label(ventana, text="SISTEMA DE REGISTRO",font=("Arial", 14))
label_encabezado.pack(padx=15, pady=15)

label_registrar = tk.Label(
    ventana,
    text="1. Registrar estudiante",
    font=("Times New Roman", 12)
)
0
label_registrar.pack(pady=(25, 5))

label_mostrar = tk.Label(
    ventana,
    text="2. Mostrar estudiantes",
    font=("Times New Roman", 12)
)
label_mostrar.pack(pady=(10, 5))

label_consultar = tk.Label(
    ventana,
    text="3. Consultar Promedio General",
    font=("Times New Roman", 12)
)
label_consultar.pack(pady=(10, 5))

label_buscar = tk.Label(
    ventana,
    text="4. Buscar estudiante",
    font=("Times New Roman", 12)
)
label_buscar.pack(pady=(10, 5))

label_salir = tk.Label(
    ventana,
    text="5. Salir",
    font=("Times New Roman", 12)
)
label_salir.pack(pady=(10, 5))

label_opcion = tk.Label(
    ventana,
    text="Elige una opcion",
    font=("Times New Roman", 12)
)
label_opcion.pack(pady=(10, 5))

entry_elegir_opcion = tk.Entry(
    ventana,
    font=("Times New Roman", 12)
)
entry_elegir_opcion.pack(pady=5)
entry_elegir_opcion.bind(
    "<Return>",
    lambda evento: menu_principal
)

frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=10)
boton_opcion = tk.Button(
frame_botones,
text="Acptar",
font=("Times New Roman", 12),
command=menu_principal
)
boton_opcion.pack(padx= 5)

label_resul = tk.Label(
    ventana, 
    text="",
    font=("Arial", 12)
)
label_resul.pack(pady=5)


ventana.mainloop()