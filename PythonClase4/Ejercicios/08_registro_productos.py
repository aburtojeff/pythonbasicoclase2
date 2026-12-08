productos = [
    {
        "codigo": "P001",
        "nombre": "Cuaderno",
        "categoria": "Papeleria",
        "precio": 45.0,
        "existencia": 12
    },
    {
        "codigo": "P002",
        "nombre": "Lapiz",
        "categoria": "Papeleria",
        "precio": 8.0,
        "existencia": 0
    },
    {
        "codigo": "P003",
        "nombre": "Carpeta",
        "categoria": "Papeleria",
        "precio": 32.5,
        "existencia": 5
    }

]

print(len(productos))
print("==================")
for producto in productos:
    print(f"Codigo: {producto["codigo"]}")
    print(f"Nombre: {producto["nombre"]}")
    print(f"Precio: {producto["precio"]}")
    print("==================")

print("========= BUSCAR UN PRODUCTO ==========")
busqueda = "Lapiz"
encontrado = None

for producto in productos:
    if producto["nombre"].lower() == busqueda.lower():
        encontrado = producto
        break

if encontrado is not None:
    print(f"Producto encontrado: {encontrado}")
else:
    print("Producto no encontrado")

print("========= FILTRAR UN PRODUCTO ==========")

print("PRODUCTOS DISPONIBLES")
for producto in productos:
    if producto["existencia"] > 0:
        print("- ", producto["nombre"], producto["precio"], producto["existencia"])

print("========= CALCULAR VALOR DE PRODUCTO ==========")

for producto in productos:
   valor = producto["precio"] * producto["existencia"]
   print(f"Producto: {producto["nombre"]}")
   print(f"Valor: C$ {valor:.2f}")

print("========= AGREGAR PRODUCTO ==========")
producto_nuevo = {
    "codigo": "P004",
    "nombre": "Folder",
    "categoria": "Papeleria",
    "precio": 5.5,
    "existencia": 10
}
productos.append(producto_nuevo)
print("==================")
for producto in productos:
    print(f"Codigo: {producto["codigo"]}")
    print(f"Nombre: {producto["nombre"]}")
    print(f"Precio: {producto["precio"]}")
    print("==================")
