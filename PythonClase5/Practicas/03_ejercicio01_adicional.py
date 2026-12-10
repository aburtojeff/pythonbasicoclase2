def calcular_costo_envio(distancia, urgente):
    if distancia <= 0:
        return None
    if distancia <= 3:
        tarifa = 30
    elif distancia <= 8:
        tarifa = 50
    else:
        tarifa = 75

    recargo = 25 if urgente else 0

    total = tarifa + recargo

    return tarifa, recargo, total

resultado = calcular_costo_envio(5, True)

if resultado is not None:
    tarifa, recargo, total = resultado
    print("Tarifa base:", tarifa)
    print("Recargo por urgencia:", recargo)
    print("Total:", total)

    print("============================")
    print("Tarifa base:", resultado[0])
    print("Recargo por urgencia:", resultado[1])
    print("Total:", resultado[2])
