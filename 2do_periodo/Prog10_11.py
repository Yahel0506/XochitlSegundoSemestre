# Programa 10: Nóminas
# Enunciado: Realizar un programa que calcule el pago semanal con horas extra. Pedir horas trabajadas y el pago por hora. Cobrar el sueldo considerando que las horas extra se pagan al doble.
# Alumnos:
    # Aldo Gael Durán Martínez
    # José Santiago Guerrero
    # Sebastián Alejandro Guerrero
    # Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

def calculateWeeklyPay(hoursWorked, hourlyRate):
    if hoursWorked <= 40:
        return hoursWorked * hourlyRate
    else:
        regularPay = 40 * hourlyRate
        extraHours = hoursWorked - 40
        extraPay = extraHours * (hourlyRate * 2)
        return regularPay + extraPay

print("Nóminas")

def main():
    hoursWorked = float(input("Ingresa las horas trabajadas en la semana: "))
    hourlyRate = float(input("Ingresa el pago por hora: "))

    weeklyPay = calculateWeeklyPay(hoursWorked, hourlyRate)

    print(f"El pago semanal es: {weeklyPay}")

print("HECHO POR:")
for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)
main()