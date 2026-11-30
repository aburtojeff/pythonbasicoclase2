#sintaxis: lista[inicio:fin]
productos = ["Arroz", "Frijoles", "Leche", "Aceite", "Azucar", "Cafe"]
print(productos)
#tomar los elemento del 1 al 3
print(productos[1:4])

#primero tres elementos
print(productos[:3])

#obtener elementos desde una posicion hasta el final
print(productos[2:])

#obtener dos ultimos elementos
print(productos[-2:])

#obtener uno de cada dos elemento 
print(productos[::2])

#invertir el orden de una lista
print(productos[::-1])

#agregar elementos
#uso de metodo append()
print("=====agregar elementos======")
productos = ["Arroz", "Frijoles", "Leche"]
print(productos)
productos.append("Aceite")
print(productos)

#agregar varios elementos
#extend
productos.extend(["Azucar", "Cafe", "Agua"])
print(productos)

prod2 = ["Galletas", "Chocolates"]
productos.extend(prod2)
print(productos)

#insertar en una posicion especifica
#insert
print("=====Insertar elementos============")
productos = ["Arroz", "Frijoles", "Leche"]
print(productos)
productos.insert(1, "Aceite")
print(productos)

#eliminar valores
#remove
productos.remove("Aceite")
print(productos)

print("=======eliminar aceite========")
productos.insert(1, "Aceite")
productos.append("Aceite")
print(productos)
productos.remove("Aceite")
print(productos)

print("=========borrar por posicion========")
#pop
productos = ["Arroz", "Frijoles", "Leche"]
print(productos)
eliminado = productos.pop(1)
print("Producto eliminado: ", eliminado)
print("Lista actual: ", productos)
productos.pop()
print(productos)

print("Ordenar lista")
precios = [350, 232, 129, 80, 300, 4]
print(precios)
precios.sort()
print(precios)
precios.sort(reverse=True)
print(precios)

print("=======sorted==========")
precios = [350, 232, 129, 80, 300, 4]
precios_ordenados = sorted(precios)
print(precios)
print(precios_ordenados)