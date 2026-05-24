# Programa 9
# Enunciado: Realizar un programa de consumo de datos móviles, pedir la cantidad de datos (gb) consumidos y el costo por gb extra, calcular el total adicional
# Alumnos:
# Aldo Gael Durán Martínez
# José Santiago Guerrero
# Sebastián Alejandro Guerrero
# Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

def calcular_costo():
    print("Calculadora de consumo de datos móviles")

    #pedir datos al usuario

    gb_consumidos = float(input("Datos consumidos:"))
    costo_por_gb= 14

    #calcular el total
    total=gb_consumidos * costo_por_gb
    print(f"Total a pagar: ', {total:.2f}")

print("HECHO POR:")
for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)
calcular_costo()
