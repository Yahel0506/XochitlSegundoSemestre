# Programa 18
# Enunciado: Realizar un programa que lea tres calificaciones, calcule el promedio e imprima si fue 10 excelente, 9 muy bien, 8 bien, 7 regular, 6 suficiente y menor a 6 reprobado
# Alumnos:
    # Aldo Gael Durán Martínez
    # José Santiago Guerrero
    # Sebastián Alejandro Guerrero
    # Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

def calcular_calificaciones():
    # Calcular el promedio
    promedio = (calificacion1 + calificacion2 + calificacion3) / 3

    # Determinar el resultado
    if promedio == 10:
        resultado = "¡excelente!"
    elif promedio >= 9:
        resultado = "¡muy bien!"
    elif promedio >= 8:
        resultado = "bien."
    elif promedio >= 7:
        resultado = "regular."
    elif promedio >= 6:
        resultado = "suficiente."
    else:
        resultado = "estás reprobado."

    if promedio.is_integer() == True:
        promedio = int(promedio)
        print(f"Tu calificación es de {promedio}, {resultado}")
    else:
        print(f"Tu calificación es de {promedio:.1f}, {resultado}")

print("HECHO POR:")
for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)

print("Calculadora de calificaciones")

while True:
    # Pedir calificaciones al usuario
    calificacion1 = input("Ingrese la primera calificación: ")
    if calificacion1.isnumeric():
        calificacion1 = float(calificacion1)
        if 0 <= calificacion1 <= 10:
            calificacion2 = input("Ingrese la segunda calificación: ")
            if calificacion2.isnumeric():
                calificacion2 = float(calificacion2)
                if 0 <= calificacion2 <= 10:
                    calificacion3 = input("Ingrese la tercera calificación: ")
                    if calificacion3.isnumeric():
                        calificacion3 = float(calificacion3)
                        if 0 <= calificacion3 <= 10:
                            break
                        else:
                            print("Por favor, ingrese una calificación entre 0 y 10.")
                    else:
                        print("Entrada no válida. Por favor, ingrese un número.")
                else:
                    print("Por favor, ingrese una calificación entre 0 y 10.")
            else:
                print("Entrada no válida. Por favor, ingrese un número.")
        else:
            print("Por favor, ingrese una calificación entre 0 y 10.")
    else:
        print("Entrada no válida. Por favor, ingrese un número.")

calcular_calificaciones()