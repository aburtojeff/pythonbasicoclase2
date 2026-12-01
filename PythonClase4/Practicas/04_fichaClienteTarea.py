cliente = {
    "codigo": input("Ingrese el codigo: "),
    "nombre": input("Ingrese el nombre: "),
    "telefono": input("Ingrese el telefono: "),
    "ciudad": input("Ingrese la ciudad: "),
    "estado": input("Ingrese el estado: "),
    "correo": input("Ingrese el correo: "),
    "puntos": int(input("Ingrese sus puntos: "))
}

print("\n******* AUMENTANDO LOS PUNTOS *******")
puntos = cliente.get("puntos", 0)
cliente["puntos"] = puntos + 50
print("Sus puntos son:", cliente["puntos"])

print("\n******* FICHA DE CLIENTE LA TAREA *******")
for c, v in cliente.items():
    print(f"{c}: {v}")

print("\n****** CONSULTAR NOMBRE *******")
print("Su nombre es:", cliente["nombre"])

print("\n****** CONSULTAR CORREO *******")
print("Su correo", cliente.get("correo", "No registrado"))

print("\n****** ACTUALIZAR VARIOS ELEMENTOS *******")
cliente.update({
    "telefono": input("Actualice su telefono: "),
    "ciudad": input("Actualice su ciudad: "),
    "estado": input("Actualice su estado: ")
})

print("\n******* FICHA DE CLIENTE *******")
for c, v in cliente.items():
    print(f"{c}: {v}")
