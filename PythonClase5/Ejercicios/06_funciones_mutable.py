def agregar_producto(nombre, producto = []):
    producto.append(nombre)
    return producto

print(agregar_producto("Arroz"))
print(agregar_producto("Frijoles"))
print(agregar_producto("Queso"))

print("=======================")

def agregar_producto_validado(nombre, producto = None):
    if producto is None:
        producto = []

    producto.append(nombre)
    return producto

print(agregar_producto_validado("Arroz"))
print(agregar_producto_validado("Frijoles"))
print(agregar_producto_validado("Queso"))

print("===========================")

def agregar_producto_lista(nombre, productos):
    productos.append(nombre)
    return productos

lista = []
print(agregar_producto_lista("Arroz", lista))
print(agregar_producto_lista("Frijolesz", lista))

