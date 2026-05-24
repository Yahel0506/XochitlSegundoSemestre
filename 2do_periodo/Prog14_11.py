# Programa 14 decidir compra
# Enunciado: realizar el programa del diagrama del examen de primer semestre:
# Aldo Gael Durán Martínez
# José Santiago Guerrero
# Sebastián Alejandro Guerrero
# Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

print("HECHO POR:")
for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)

print("decidir compra")

dinero = float(input("dime tu dinero:"))

precio = float(input("dime el precio, :"))

if dinero < precio:
    print("no te alcanza ")

else:
    print("si te alcanza pa")