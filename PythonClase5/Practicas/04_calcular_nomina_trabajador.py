def calcular_salario(horas, tarifa, bono=0):
    if horas < 0 or tarifa < 0 or bono < 0:
        return None
    salario_base = horas * tarifa
    salario_total = salario_base + bono
    return salario_base, bono, salario_total

horas = float(input("Ingrese las horas trabajadas:  "))
tarifa = float(input("Ingrese el pago por horas:  "))
bono = float(input("Ingrese el bono:  "))

resultado = calcular_salario(horas, tarifa, bono)

if resultado is None:
    print("Los datos ingresados no son validos.")
else:
    salario_base, bono, salario_total = resultado
    print("\n ====== NOMINA DEL TRABAJADOR ========")
    print(f"Salario base: C$ {salario_base:.2f}")
    print(f"Bono: C$ {bono:.2f}")
    print(f"Salario total: C$ {salario_total:.2f}")

