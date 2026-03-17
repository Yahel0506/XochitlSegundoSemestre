# Programa 4
# Enunciado: Realizar un programa que realice las operaciones aritméticas de suma, resta, multiplicación y división.
# Alumnos:
    # Aldo Gael Durán Martínez
    # José Santiago Guerrero
    # Sebastián Alejandro Guerrero
    # Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

def sumar(num1, num2):
    return num1 + num2
def restar(num1, num2):
    return num1 - num2
def multiplicar(num1, num2):
    return num1 * num2
def dividir(num1, num2):
    return num1 / num2

def main():
    print("Calculadora aritmetica")
    num1 = float(input('Digite un numero: '))
    num2 = float(input('Digite otro numero: '))
    print("1. Sumar")
    print("2.Restar")
    print("3. multiplicar")
    print("4. dividir")

    operation = input('Digite su operacion: ')

    if operation == '1':
        print(sumar(num1, num2))
    else:
        if operation == '2':
            print(restar(num1, num2))
        else:
            if operation == '3':
                print(multiplicar(num1, num2))
            else:
                if operation == '4':
                    print(dividir(num1, num2))
                else:
                    print('Tu mamada no existe')
                    main()

main()