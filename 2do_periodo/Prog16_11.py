# Programa 16
# Enunciado: Realizar un programa que lea un programa que lea el año actual y el año de nacimiento, que imprima la edad, si es bebé, es niño, adolescente, adulto o adulto mayor
# 0-2 bebé, 3-13 niño, 14-20 adolescente, 21-59 adulto, +60 adulto mayor
# Alumnos:
# Aldo Gael Durán Martínez
# José Santiago Guerrero
# Sebastián Alejandro Guerrero
# Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python
from datetime import date

def main():
    ano_actual = date.today().year

    while True:
        try:
            ano_nacimiento = int(input("Ingresa tu año de nacimiento: "))
            break  # Sale del bucle si el input es válido
        except ValueError:
            print("error")

    edad = ano_actual - ano_nacimiento

    if 0 <= edad <= 2:
        print("Eres un bebé")
    elif 3 <= edad <= 13:
        print("Eres un niño")
    elif 14 <= edad <= 20:
        print("Eres un adolescente")
    elif 21 <= edad <= 59:
        print("Eres un adulto")
    elif 60 <= edad <= 100:
        print("Eres un adulto mayor")
    else:
        print("Año de nacimiento fuera de rango.")

print("HECHO POR:")
for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)

main()