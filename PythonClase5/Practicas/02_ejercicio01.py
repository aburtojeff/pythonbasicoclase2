def calcular_costo_envio(distancia, urgente):
    if distancia <= 0:
        return None
    if distancia <= 3:
        tarifa = 30
    elif distancia <= 8:
        tarifa = 50
    else:
        tarifa = 75


    if urgente:
        tarifa += 25

    return tarifa

#programa principal
distancia = float(input("Ingrese la distancia en kilometro:  "))

respuesta = input("El envio es urgente? (S/N):  ").lower()

urgente = respuesta == "s"

#if respuesta == "s":
 #   urgente = True
#else:
#    urgente =   False

costo = calcular_costo_envio(distancia, urgente)

if costo is None:
    print("La distancia ingresada no es valida")
else:
    print("===========================")
    print(f"Distancia: {distancia}")
    print(f"Envio urgente: {"Si" if urgente else "No"}")
    print(f"Costo del envio: C$ {costo:.2f}")
