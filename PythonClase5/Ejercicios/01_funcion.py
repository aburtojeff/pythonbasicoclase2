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

def mostrar_separador():
    print("===============================")

def calcular_subtotal(precio, existencia):
    return precio * existencia 

for p in productos:
    precio = p["precio"]
    existencia = p["existencia"]
    #print(f" - Nombre: {p["nombre"]} : C$ { precio * existencia}")
    print(f" - Nombre: {p["nombre"]} : C$ {calcular_subtotal(precio, existencia)}")
    mostrar_separador()

mostrar_separador()
def total_general(lista_producto):
    total = 0 
    for p in lista_producto:
        total += calcular_subtotal(p["precio"], p["existencia"])
    return total

total_gran = total_general(productos)
print(f"Total general = {total_gran:.2f}")

def mostrar_bienvenida ():
    mostrar_separador()
    print("BIENVENIDO A NUESTRA TIENDA")
    mostrar_separador()

mostrar_bienvenida()