# Programa 15
# Enunciado: Realizar un programa que realice los cuatro ejemplos vistos en clase
# Alumnos:
# Aldo Gael Durán Martínez
# José Santiago Guerrero
# Sebastián Alejandro Guerrero
# Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

print("Recopilación de ejemplos")
print("HECHO POR:")
for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)

#Ejemplo 1
edad = 18
if edad < 18:
    print("Eres menor de edad")
elif edad == 18:
    print("Acabas de cumplir la mayoría de edad")
else:
    print("Eres mayor de edad")


#Ejemplo 2
num=int(input("Digite un numero: "))
if num == 0:
    print("El número es 0")
else:
    if num<0:
        print("El numero es negativo")

#Ejemplo 3
x=10
if x%2 == 0:
    print("x es par")
else:
    print("x es impar")

#Ejemplo 4
num = int(input("Digite numero:"))
if (num > 0):
    print("Positivo")
elif (num< 0 ):
    print("Negativo")
elif (num == 0):
    print("igual")