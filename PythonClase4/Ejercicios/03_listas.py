productos1 = ["Arroz", "Frijoles", "Leche", "Aceite", "Azucar"]

print(productos1)
productos2 = []
print(productos2)

precios = [45, 35, 20, 78]

print(productos1[0])
print(productos1[1])
print(productos1[2])
print(productos1[3])
print(productos1[4])
print("=====================")
print(productos1[-1])
print(productos1[-2])

print("=========cambiar valor============")
print(productos1)
productos1[0] = "Frijoles rojo"
#print(productos1[0])
print(productos1)

print("========Tamaño de lista===========")
print(len(productos1))

print("=======Sobre indice============")
print(productos1[-4])
print(productos1[-5])
#print(productos1[-6])
print("========Validar indice============")
cnt = len(productos1)
for i in range(0,50):
    if i >= 0 and i < cnt:
        print(productos1[i])
    else:
        print(f"Indice {i} no existe en la lista")