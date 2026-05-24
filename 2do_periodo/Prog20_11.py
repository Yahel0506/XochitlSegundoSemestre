# Programa 20
# Enunciado: Realizar un programa que lea dos números e indique si son iguales, o cuál es mayor y cuál es el menor
# Alumnos:
# Aldo Gael Durán Martínez
# José Santiago Guerrero
# Sebastián Alejandro Guerrero
# Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

def pedir_numero(mensaje):
    while True:
        dato = input(mensaje)
        try:
            numero = int(dato)
            return numero
        except ValueError:
            print("Póngase serio bro, eso no es un número válido")

# Pedir números con validación
num1 = pedir_numero("Digite el primer número: ")
num2 = pedir_numero("Digite el segundo número: ")

# Comparaciones
if num1 == num2:
    print("Los números son iguales")
elif num1 > num2:
    print("El primer número es mayor que el segundo")
else:
    print("El segundo número es mayor que el primero")
    print("Realizado por:")
    print("Aldo Gael Durán Martínez")
    print("Sebastián Alejandro Guerrero")
    print("José Santiago Guerrero")
    print("Angel Yahel López Zepeda")