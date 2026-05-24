# Angel Yahel López Zepeda

print("Entradas al cine")
print("Hecho por: Angel Yahel López Zepeda")

def main():
    MINORSPRICE = 20
    ADULTSPRICE = 50

    age = int(input("Ingresa tu edad: "))

    if age < 18:
        print(f"Eres menor de edad, tu entrada vale ${MINORSPRICE}")
    else:
        print(f"Eres mayor de edad, tu entrada vale ${ADULTSPRICE}")

    if input("¿Calcular otro boleto? (s/n): ") == "s":
        main()

main()