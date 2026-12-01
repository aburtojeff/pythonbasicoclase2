#dict = {key: value, .....}

cliente = {
    "nombre": "Ana",
    "edad": 25,
    "telefono": 87878989,
    "ciudad": "Managua"
}
print(cliente)
print(cliente["nombre"])
print(cliente["edad"])

#agregar nuevas claves
cliente["correo"] = "ana@gmail.com"
print(cliente)
cliente["nombre"] = "Jeffrey"
print(cliente)

#consultar llave que no exista
#print(cliente["cedula"])
print("cedula", cliente.get("cedula"))
print("cedula", cliente.get("cedula", "No existe"))

if "cedula" in cliente:
    print("cedula: ", cliente["cedula"])
else:
    print("Usted no tiene cedula")

if "correo" in cliente:
    print("Email: ", cliente["correo"])
else:
    print("Usted no tiene una direccion de email")

#consultar las llaves key()
print(cliente.keys())

#consultar los valores
print(cliente.values())

#recorrer diccionario con items
for clave, valor in cliente.items():
    print(f"{clave}: {valor}")

#actualizar varios campos con update()
cliente.update({
    "telefono": "99999999",
    "correo": "jeffrey@gmail.com"
})
print(cliente)


#actualizar varios campos con update()
cliente.update({
    "cedula": "43-878787-8282M",
    "estado": "activo"
})
print(cliente)

#actualizacion segura utilizando get()
cliente = {
    "nombre": "Ana",
    "edad": 45
}

cedula = cliente.get("cedula", "n/a")
puntos = cliente.get("puntos", 0)
cliente["puntos"] = puntos + 10

#print(cedula)
print(cliente)

puntos = cliente.get("puntos", 0)
cliente["puntos"] = puntos + 10
print(cliente)

#eliminar una clave con pop()
cliente = {
    "nombre": "Ana",
    "edad": 45,
    "ciudad": "Managua"
}

ciudad_eliminada = cliente.pop("ciudad", None)
print(cliente)
print("Llave eliminada:", ciudad_eliminada)

ciudad_eliminada = cliente.pop("ciudad", None)
print("Llave eliminada:", ciudad_eliminada)

