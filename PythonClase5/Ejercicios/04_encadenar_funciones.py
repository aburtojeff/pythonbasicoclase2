def calcular_subtotal(precio, cantidad):
    return precio * cantidad

def calcular_descuento(subtotal, porcentaje):
    descuento = subtotal * porcentaje / 100
    return descuento

def calcular_total(subtotal, descuento):
    return subtotal - descuento

subtotal = calcular_subtotal(200, 3)
descuento = calcular_descuento(subtotal, 10)
total = calcular_total(subtotal, descuento)

print("Subtotal", subtotal)
print("Descuento", descuento)
print("Total a pagar", total)


def calcular_datos_venta(precio, cantidad):
    subtotal = calcular_subtotal(precio, cantidad)
    descuento = calcular_descuento(subtotal, 10)
    total = calcular_total(subtotal, descuento)
    return subtotal, descuento, total

st, ds, t = calcular_datos_venta(200, 3)
print("Subtotal", st)
print("Descuento", ds)
print("Total a pagar", t)

print(calcular_datos_venta(200, 3))
salida = calcular_datos_venta(200, 3)
print(salida)
print(salida[0])


