# Programa 24
# Enunciado: Realizar un programa que lea dos números e indique cuál de ellos es par o impar
# Alumnos:
# Aldo Gael Durán Martínez
# José Santiago Guerrero
# Sebastián Alejandro Guerrero
# Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

def pedir_numero(mensaje):
    while True:
        try:
            num = int(input(mensaje))
            return num
        except ValueError:
            print("Bro, pon un numero válido")

num1 = pedir_numero("Primer número: ")
num2 = pedir_numero("Segundo número: ")

if num1 % 2 == 0:
    print(f"El número {num1} es par")
else:
    print(f"El número {num1} es impar")
if num2 % 2 == 0:
    print(f"El número {num2} es par")
else:
    print(f"El número {num2} es impar")

for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)