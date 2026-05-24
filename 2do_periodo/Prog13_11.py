# Programa 13
# Enunciado: pedir largo y alto de la pared para calcular el area y determinar cuantos litros de
# pintura se necesitan si un litro de pintura cubre 10 metros cuaadrados :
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

print("costo de pintura")

LargoDePared = float(input("dime el largo de la pared:"))

AltoDePared = float(input("dime el alto de la pared:"))

LitroDePintura=10

AreaDePared=float(LargoDePared*AltoDePared)

CostoDePintura=AreaDePared/LitroDePintura

print("CANTIDAD DE LITROS", CostoDePintura)