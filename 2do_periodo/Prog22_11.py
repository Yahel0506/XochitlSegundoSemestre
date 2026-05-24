# Programa 22
# Enunciado: Realizar un programa que lea un carácter e indique en la salida si el carácter es una vocal minúscula o mayúscula o si es una consonante
# Alumnos:
# Aldo Gael Durán Martínez
# José Santiago Guerrero
# Sebastián Alejandro Guerrero
# Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python


print("Realizado por:")
print("Aldo Gael Durán Martínez")
print("Sebastián Alejandro Guerrero")
print("José Santiago Guerrero")
print("Angel Yahel López Zepeda")

while True:
    caracter = input("Ingresa SOLO una letra: ")

    # Validar que sea un solo carácter
    if len(caracter) != 1:
        print("Póngase serio bro, solo es UN carácter.\n")
        continue

    # Validar que sea letra
    if not caracter.isalpha():
        print("Eso no es una letra bro, intenta de nuevo.\n")
        continue

    # Clasificación
    if caracter in "aeiou":
        print("Es una vocal minúscula")
    elif caracter in "AEIOU":
        print("Es una vocal mayúscula")
    else:
        print("Es una consonante")

    break