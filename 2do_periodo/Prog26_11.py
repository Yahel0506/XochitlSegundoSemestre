# Programa 26
# Enunciado: Realizar un programa que lea 3 calificaciones e imprima el promedio, cuántas calificaciones están aprobadas y cuántas reprobadas
# Alumnos:
# Aldo Gael Durán Martínez
# José Santiago Guerrero
# Sebastián Alejandro Guerrero
# Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

def pedir_calificacion(num):
    while True:
        try:
            cal = float(input(f"Dame la calificación {num} (0-10): "))
            if 0 <= cal <= 10:
                return cal
            else:
                print("Error, introduce un número del 0 al 10")
        except ValueError:
            print("Eso no es un número, sea serio bro")

# Pedir calificaciones
cal1 = pedir_calificacion(1)
cal2 = pedir_calificacion(2)
cal3 = pedir_calificacion(3)

# Calcular promedio
promedio = (cal1 + cal2 + cal3) / 3

# Clasificación
reprobadas = []
aprobadas = []

for cal in [cal1, cal2, cal3]:
    if cal <= 5:
        reprobadas.append(cal)
    else:
        aprobadas.append(cal)

# Resultados
print("\n=== RESULTADOS ===")
print(f"Promedio: {promedio:.2f}")
print("Calificaciones aprobadas:", aprobadas)
print("Calificaciones reprobadas:", reprobadas)

for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)
