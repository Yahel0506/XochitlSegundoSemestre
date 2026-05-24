# Programa 25
# Enunciado: Realizar un programa que simule el funcionamiento de una calculadora, deberá realizar las operaciones aritméticas +,-,/,*, raíz cuadrada, elevar al cuadrado un número, seno, coseno y tangente
# Alumnos:
# Aldo Gael Durán Martínez
# José Santiago Guerrero
# Sebastián Alejandro Guerrero
# Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

import math


def pedir_numero(mensaje):
    while True:
        try:
            num = float(input(mensaje))
            return num
        except ValueError:
            print("Error, valores no válidos")


def pedir_opcion():
    while True:
        print("\n===  CALCULADORA  ===")
        print("1. Suma")
        print("2. Resta")
        print("3. Multiplicación")
        print("4. División")
        print("5. Raíz cuadrada")
        print("6. Elevar al cuadrado")
        print("7. Seno")
        print("8. Coseno")
        print("9. Tangente")
        print("0. Salir")

        opcion = input("Elige una opción: ")

        if opcion in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]:
            return opcion
        else:
            print("Esa opción ni existe bro, intenta otra vez ")


while True:
    opcion = pedir_opcion()

    if opcion == "0":
        print("Saliendo...adiós bro")
        break

    # Operaciones básicas (2 números)
    if opcion in ["1", "2", "3", "4"]:
        num1 = pedir_numero("Dame el primer número: ")
        num2 = pedir_numero("Dame el segundo número: ")

        if opcion == "1":
            print("Resultado:", num1 + num2)
        elif opcion == "2":
            print("Resultado:", num1 - num2)
        elif opcion == "3":
            print("Resultado:", num1 * num2)
        elif opcion == "4":
            if num2 != 0:
                print("Resultado:", num1 / num2)
            else:
                print("No seas pelele, no se divide entre 0 ")

    # Operaciones de un solo número
    elif opcion == "5":
        num = pedir_numero("Dame el número: ")
        if num >= 0:
            print("Resultado:", math.sqrt(num))
        else:
            print("No existe raíz real de números negativos")

    elif opcion == "6":
        num = pedir_numero("Dame el número: ")
        print("Resultado:", num ** 2)

    elif opcion in ["7", "8", "9"]:
        num = pedir_numero("Dame el ángulo en grados: ")
        rad = math.radians(num)  # convertir a radianes

        if opcion == "7":
            print("Resultado:", math.sin(rad))
        elif opcion == "8":
            print("Resultado:", math.cos(rad))
        elif opcion == "9":
            print("Resultado:", math.tan(rad))

for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)