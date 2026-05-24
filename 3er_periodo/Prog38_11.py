# Programa 38
# Enunciado: Realizar un programa que lea un color y posteriormente preguntar cuántas veces se imprimirá
# el color, también el número de la iteración antes del color
# Alumnos:
    # Aldo Gael Durán Martínez
    # José Santiago Guerrero
    # Sebastián Alejandro Guerrero
    # Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

while True:
    color = input("Ingresa un color: ")

    if not (color.isalpha() and len(color) >= 3):
        print("Ingresa un color válido.")
    else:
        break

while True:
    iterations = input("Ingresa el número de veces que quieres que se repita el color: ")

    if not iterations.isdigit() or int(iterations) <= 0:
        print("Ingresa un número válido para las iteraciones.")
    else:
        iterations = int(iterations)
        break

for i in range(iterations):
    print(f"{i+1}, {color}")

