# Programa 11
# Enunciado: Realizar un programa que lea cuanto ahorra una persona cada semana y calcular cuanto tendrá en 6 meses, un año y 2 años
# Alumnos:
# Aldo Gael Durán Martínez
# José Santiago Guerrero
# Sebastián Alejandro Guerrero
# Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python
# Programa de ahorro mensual

print("HECHO POR:")
for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)

ahorro_semanal = float(input("¿Cuánto ahorras por semana? $: "))

# Cálculos
semanas_6_meses = 26
semanas_1_anio = 52
semanas_2_anios = 104

total_6_meses = ahorro_semanal * semanas_6_meses
total_1_anio = ahorro_semanal * semanas_1_anio
total_2_anios = ahorro_semanal * semanas_2_anios

# Resultados
print("\n--- RESULTADOS ---")
print(f"Ahorro en 6 meses: ${total_6_meses:.2f}")
print(f"Ahorro en 1 año: ${total_1_anio:.2f}")
print(f"Ahorro en 2 años: ${total_2_anios:.2f}")
