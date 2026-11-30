dias_atencion = (
    "Lunes",
    "Martes",
    "Miercoles",
    "Jueves",
    "Viernes"
)
horarios = ("08:00 am", "05:00 pm")

print(dias_atencion[0])

print(dias_atencion[-1])

apertura, cierre = horarios
print("Apertura: ", apertura)
print("Cierre: ", cierre)

if "Sabado" in dias_atencion:
    print("La sucursal atiende los sabados")
else:
    print("La sucursal no atiende los sabados")

for dias in dias_atencion:
    print(dias)

print(len(dias_atencion), "dias")