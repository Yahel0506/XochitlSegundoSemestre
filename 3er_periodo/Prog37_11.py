# Programa 37
# Enunciado: Realizar un programa que lea el nombre de una persona y lo imprime 100 veces, utilizando la
# coma para separar el nombre y agregarle el número que corresponde a cada iteración.
# Alumnos:
    # Aldo Gael Durán Martínez
    # José Santiago Guerrero
    # Sebastián Alejandro Guerrero
    # Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

while True:
    name = input("Ingresa tu nombre: ")

    if name.isalpha() and len(name) >= 3:
        break
    else:
        print("Ingresa un nombre válido.")

for i in range(100):
    print(f"{i+1}, {name}")