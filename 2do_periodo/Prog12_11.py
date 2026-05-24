# Programa 12
# Enunciado: Realizar un programa que calcule las calorías quemadas al hacer ejercicio, que pida minutos realizados, calorias quemadas por minuto y que calcule el total de calorías
# Alumnos:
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

# Pedir datos al usuario
minutos = float(input("¿Cuántos minutos hiciste ejercicio?: "))
calorias_por_minuto = float(input("¿Cuántas calorías quemas por minuto?: "))

# Cálculo
total_calorias = minutos * calorias_por_minuto

# Resultado
print("\n--- RESULTADO ---")
print(f"Calorías quemadas: {total_calorias:.2f} calorías")