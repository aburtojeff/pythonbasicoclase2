def calcular_salario(horas, tarifa, bono = 0):
    if horas < 0 or tarifa < 0 or bono < 0:
        return None
    salario_base = horas * tarifa 
    salario_total = salario_base + bono
    return salario_base, bono, salario_total

def resgistrar_empleado(cantidad):
    nomina = []
    for i in range(1, cantidad + 1):
        print(f"\n ==== EMPLEADO N° {i} =====")
        nombre = input("Nombre:  ")
        horas = float(input("Horas trabajadas:  "))
        tarifa = float(input("Pago por horas:  "))
        bono = float(input("Bono:  "))

        resultado = calcular_salario(horas, tarifa, bono)

        if resultado is None:
            print("Datos no validos")
        else:
            salario_base, bono, salario_total = resultado
            empleado = {
                "nombre": nombre,
                "horas": horas,
                "tarifa": tarifa,
                "salario_base": salario_base,
                "bono": bono,
                "salario_total": salario_total
            }
            nomina.append(empleado)

    return nomina

def mostrar_nomina(nomina):
    print("\n ===== RESUMEN DE NOMINA ======")
    total_general = 0

    for empleado in nomina:
        print(f"Empleado: {empleado["nombre"]}")
        print(f"Base: C$ {empleado["salario_base"]:.2f}")
        print(f"Bono: C$ {empleado["bono"]:.2f}")
        print(f"Total: C$ {empleado["salario_total"]:.2f}")
        total_general += empleado["salario_total"]

    print("=======================")
    print(f"Total general: C$ {total_general:.2f}")

cantidad = int(input("¿Cuanto empleados desea ingresar?:  "))
lista_nomina = resgistrar_empleado(cantidad)
mostrar_nomina(lista_nomina)
