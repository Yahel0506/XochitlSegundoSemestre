# Programa 17
# Enunciado: realizar un programa que lea tres calificaciones e imprima el promedio e indique
# si esta aprobado o reprobado :
# Aldo Gael Durán Martínez
# José Santiago Guerrero
# Sebastián Alejandro Guerrero
# Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

print("HECHO POR:")
for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)

while True:
    print("eres listo??")
    materia1 = (input("cuanto sacaste en la primer materia?:"))

    if materia1.isnumeric():
        materia1 = float(materia1)
    else:
        print("Error bro")
        continue

    materia2 = (input("cuanto sacaste en la segunda materia?:"))
    if materia2.isnumeric():
        materia2 = float(materia2)
    else:
        print("Error lil bro")
        continue

    materia3 = (input("cuanto sacaste en la tercer materia?:"))
    if materia3.isnumeric():
        materia3 = float(materia3)
    else:
        print("Error bro")
        continue

    promedio = (materia1+materia2+materia3)
    promedioTotal = promedio/3
    print(promedioTotal)

    if promedioTotal >= 6 and promedioTotal <= 10:
        print("eres listo aprobaste")
        break
    elif promedioTotal <= 5.99 and promedioTotal >= 0:
        print("reprobaste eres estupido")
        break
    else:
        print("error w")
        continue