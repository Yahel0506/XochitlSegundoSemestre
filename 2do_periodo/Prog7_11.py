# Programa 7: Convertidor metros y pulgadas
# Enunciado: Realizar un programa que calcule los metros cuadrados de una habitación. Solicitar largo y ancho de la habitación y calcular cuántos metros cuadrados tiene. Imprimir los metros cuadrados y convertierlos a pulgadas.
# Alumnos:
    # Aldo Gael Durán Martínez
    # José Santiago Guerrero
    # Sebastián Alejandro Guerrero
    # Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

def convertToSquareMeters(length, width):
    return length * width

def convertToSquareInches(squareMeters):
    return squareMeters * 1550.0031

print("Convertidor metros y pulgadas")

def main():
    length = float(input("Ingresa el largo de la habitación en metros: "))
    width = float(input("Ingresa el ancho de la habitación en metros: "))

    squareMeters = convertToSquareMeters(length, width)
    squareInches = convertToSquareInches(squareMeters)

    print(f"Metros cuadrados de la habitación: {squareMeters}")
    print(f"Pulgadas cuadradas de la habitación: {squareInches}")

print("HECHO POR:")
for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)
main()
