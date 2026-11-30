factura = {
    "nombre": "Cuaderno",
    "precio": 45.00,
    "cantidad": 12,
    "descuento": False
}

n = factura["nombre"]
p = factura["precio"]
c = factura["cantidad"]
d = factura["descuento"]

print(f"Producto: {n} ")
print(f"Precio: {p}")
print(f"Cantidad: {c}")
if d:
    print("Descuento: Si aplica")
else:
    print("Descuento: No aplica")