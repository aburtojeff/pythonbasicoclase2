nomina = [
    {
        "nombre": "Juan",
        "horas": 8,
        "tarifa": 500,
        "bono": 500
    },
    {
        "nombre": "Mateo",
        "horas": 5,
        "tarifa": 500,
        "bono": 300
    },
    {
        "nombre": "Marcos",
        "horas": 7,
        "tarifa": 500,
        "bono": 300
    },
    {
        "nombre": "Lucas",
        "horas": 4,
        "tarifa": 500,
        "bono": 360
    }
]

def calcular_salario(nombre, horas, tarifa, bono = 0):
    if horas and tarifa <= 0:
        return None
    else:
        print(nombre)
        resultado = horas * tarifa
        salario_final = resultado + bono
    return salario_final


for nominas in nomina:
    print(f"Nombre: {nominas["nombre"]}")
    print(f"Horas: {nominas["horas"]}")
    print(f'Tarifa: {nominas["tarifa"]}')
    print(f"Bono: {nominas["bono"]}")
    print("=========================")




resultado = calcular_salario(nombre="Juan", horas= 8, tarifa= 500, bono=200)
print(resultado)