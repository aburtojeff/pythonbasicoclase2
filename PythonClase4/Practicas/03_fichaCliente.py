# ficha de cliente de una empresa
cliente = {
    "codigo": "C001",
    "nombre": "Carlos Ruiz",
    "telefono": "88887777",
    "ciudad": "Managua",
    "estado": "Pendiente"
}

# mostrar el nombre
print(cliente["nombre"])

# consultar si correo existe
print("correo", cliente.get("correo", "No registrado"))

# actualizar el telefono
cliente["telefono"] = "00001111"

# agregar varios valores
cliente.update({
    "ciudad": "Leon",
    "estado": "Activo"
})
print(cliente)

# agregar el correo
cliente["correo"] = "carlosruiz@gmail.com"
print(cliente)

# agregar puntos con get()
puntos = cliente.get("puntos", 0)
cliente["puntos"] = puntos + 50
print(cliente)

# mostrar todo el registro con items()
for clave, valor in cliente.items():
    print(f"{clave}: {valor}")