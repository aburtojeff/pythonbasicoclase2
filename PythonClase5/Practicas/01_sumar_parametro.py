def dividir (numerador, denominador):
    print(f"{numerador} / {denominador}")

    if denominador == 0:
            print("Operacion por cero no es permitida")
            return
    
    resultado = numerador / denominador
    print(f"Resultado = {resultado}")

dividir(25, 5)
dividir(5, 25)

dividir(denominador=25, numerador=100)
dividir(denominador=25, numerador=0)
dividir(0, 25)
dividir(25, 0)

