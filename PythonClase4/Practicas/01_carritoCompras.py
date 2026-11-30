carrito = ["Arroz", "Frijoles", "Aceite", "Azucar", "Cafe"]
print(carrito)

#agregar un producto
print("\n=======Agregar un producto=======")
carrito.append("Leche")
print(carrito)

#insertar un producto
print("\n======Insertar un producto========")
carrito.insert(1, "Sal")
print(carrito)

#eliminar un producto
print("\n======Eliminar un producto=========")
carrito.remove("Aceite")
print(carrito)

#eliminar un producto especifico
print("\n======Eliminar el producto en la posicion 2========")
eliminado = carrito.pop(1)
print("Producto eliminado: ",eliminado)
print(carrito)

#ordenar alfabeticamente
print("\n=====Ordenar los productos alfabeticamente========")
carrito.sort()
print(carrito)

#mostrar todos los productos
print("\n=====Mostrar todos los productos=======")
print(carrito[0:6])

#mostrar los 3 primeros
print("\n=====Mostrar los 3 primeros productos========")
print(carrito[:3])

#mostrar los 2 ultimos
print("\n=====Mostrar los 2 ultimos productos=========")
print(carrito[-2:])

print("\n===== agregar varios productos=========")
carrito.extend(["Pan", "Huevos"])
print(carrito)

carrito.sort()

print("\n====Carrito actualizado======")
print(carrito)