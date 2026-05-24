# Programa 6: Figuras Geométricas
# Enunciado: Realizar un programa que calcule el área y perímetro de un triángulo, círculo y un cuadrado.
# Alumnos:
    # Aldo Gael Durán Martínez
    # José Santiago Guerrero
    # Sebastián Alejandro Guerrero
    # Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python


def calculateTriangle(base, height, sides):
    area = (base * height) / 2
    perimeter = sum(sides)
    return area, perimeter

def calculateCircle(radius):
    import math
    area = math.pi * radius ** 2
    perimeter = 2 * math.pi * radius
    return area, perimeter

def calculateSquare(side):
    area = side ** 2
    perimeter = 4 * side
    return area, perimeter

print("Figuras Geométricas")

def main():
    print("¿Qué figura deseas calcular?")
    print("1. Triángulo")
    print("2. Círculo")
    print("3. Cuadrado")
    choice = input("Ingresa el número de la figura: ")

    if choice == "1":
        base = float(input("Ingresa la base del triángulo: "))
        height = float(input("Ingresa la altura del triángulo: "))
        sides = [float(input(f"Ingresa el lado {i+1} del triángulo: ")) for i in range(3)]
        area, perimeter = calculateTriangle(base, height, sides)
        print(f"Área del triángulo: {area}")
        print(f"Perímetro del triángulo: {perimeter}")
        main()
    elif choice == "2":
        radius = float(input("Ingresa el radio del círculo: "))
        area, perimeter = calculateCircle(radius)
        print(f"Área del círculo: {area}")
        print(f"Perímetro del círculo: {perimeter}")
        main()
    elif choice == "3":
        side = float(input("Ingresa el lado del cuadrado: "))
        area, perimeter = calculateSquare(side)
        print(f"Área del cuadrado: {area}")
        print(f"Perímetro del cuadrado: {perimeter}")
        main()
    else:
        print("Opción no válida.")
        main()

print("HECHO POR:")
for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)
main()