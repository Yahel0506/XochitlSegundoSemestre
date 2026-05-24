# Programa 8
# Enunciado: Realizar un programa despachador de gasolina , pedir la cantidad de litros cargados y el precio por litro y calcular el total a pagar
# Alumnos:
# Aldo Gael Durán Martínez
# José Santiago Guerrero
# Sebastián Alejandro Guerrero
# Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

def despachador_gasolina():
    print("Despachador de Gasolina")

    precio_litro = 24.8

    litros=float(input("Ingrese la cantidad de litros: "))

    total = litros * precio_litro

    print(f"Litros cargados: {litros}")
    print(f"Precio por litro: ${precio_litro}")
    print(f"Total a pagar: ${total:.2f}")

print("HECHO POR:")
for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)
despachador_gasolina()
