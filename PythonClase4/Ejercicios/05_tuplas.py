dias_atencion = (
    "Lunes",
    "Martes",
    "Miercoles",
    "Jueves",
    "Viernes",
    "Sabados"
)
print(dias_atencion)

print(dias_atencion[0])
print(dias_atencion[2])
print(dias_atencion[-1])

print(dias_atencion[:3])

#Listas son inmutables
coordenadas = (22988.87, 43.98)

print(len(dias_atencion))
print(len(coordenadas))

# in (si un elemento existe)
print("Lunes" in dias_atencion)
print("Domingo" in dias_atencion)

#recorrer
for dia in dias_atencion:
    print(dia)

for i in range(0,len(dias_atencion)):
    print(i, dias_atencion[i])