def mostrar_separador(titulo):
    print(f"============ {titulo.upper()} ===================")


def paso_uno():
    print("Primero: Verificar los datos")

def paso_dos():
    print("Segundo: Procesar la informacion")

mostrar_separador("orden de ejecucion")
print("Inicio del Programa")
paso_uno()
paso_dos()
print("Fin del Programa")

mostrar_separador("saludar")
def saludar(nombre):
    print(f"Bienvenido, {nombre}")

saludar("Jeffrey")
saludar("Margarita")
saludar("Maria")

mostrar_separador("registrar -- argumentos posicionales")
def registrar_cliente(nombre, edad, ciudad):
    print("Nombre:", nombre)
    print("Edad:", edad)
    print("Ciudad:", ciudad)

registrar_cliente("Jeffrey", 35, "Managua")

mostrar_separador("cambiar el orden de ejecucion")
registrar_cliente(49,"Jeffrey", "Managua")

mostrar_separador("argumento nombrados o keyword argumentS")
registrar_cliente(
    ciudad="Leon",
    edad=90,
    nombre="Pedro"
)

mostrar_separador("argumento nombrados y keyword argumentS")
registrar_cliente("Juan", ciudad="Boaco", edad=38)
