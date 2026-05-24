# Programa 19
# Enunciado: Realizar un programa que lea el precio de un articulo y calcule el precio neto sumando el iva.
# Que imprima el precio del articulo sin iva, el precio del articulo con iva y el precio neto aumentándole el iva.
# Tener en cuenta que el iva es 16% sobre el precio del producto
# Alumnos:
# Aldo Gael Durán Martínez
# José Santiago Guerrero
# Sebastián Alejandro Guerrero
# Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

while True:
    try:
        precio = float(input("Ingresa el precio del artículo: "))

        # Validar que no sea negativo
        if precio < 0:
            print("El precio no puede ser negativo, intenta de nuevo.\n")
        else:
            break  # Si todo está bien, salir del ciclo

    except ValueError:
        print("Ingresa un número válido, nada de letras bro.\n")

# Calcular IVA (16%)
iva = precio * 0.16

# Precio con IVA
precio_con_iva = precio + iva

# Mostrar resultados
print("\n--- RESULTADOS ---")
print(f"Precio sin IVA: ${precio:.2f}")
print(f"IVA (16%): ${iva:.2f}")
print(f"Precio con IVA: ${precio_con_iva:.2f}")
print(f"Precio neto con IVA: ${precio_con_iva:.2f}")

for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)