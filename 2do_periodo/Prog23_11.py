# Programa 23
# Enunciado: Realizar un programa que lea 3 números y determine cuál es el mayor, y cuál es el menor
# Alumnos:
# Aldo Gael Durán Martínez
# José Santiago Guerrero
# Sebastián Alejandro Guerrero
# Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

def pedir_numero(num):
    while True:
        try:
            valor = float(input(f"Escribe un número{num}:"))
            return valor
        except ValueError:
            print("Bro sea serio, pon un número")


num1 = pedir_numero(1)
num2 = pedir_numero(2)
num3 = pedir_numero(3)

numeros = [num1, num2, num3]

mayor = max(numeros)
menor = min(numeros)

print("\n=== RESULTADOS ===")
print("El número mayor es ", mayor)
print("El menor es ", menor)

for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)