# Programa 21
# Enunciado: Realizar un programa que lea tu signo zodiacal e imprima tu horoscopo
# Alumnos:
# Aldo Gael Durán Martínez
# José Santiago Guerrero
# Sebastián Alejandro Guerrero
# Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

signos_validos = [
    "aries", "tauro", "geminis", "géminis", "cancer", "cáncer",
    "leo", "virgo", "libra", "escorpio", "sagitario",
    "capricornio", "acuario", "piscis"
]

while True:
    signo = input("Ingresa tu signo zodiacal: ").lower().strip()

    # Validar que no esté vacío
    if signo == "":
        print("No dejes vacío bro")
        continue

    # Validar que no tenga números
    if any(char.isdigit() for char in signo):
        print("Póngase serio bro, no meta números")
        continue

    # Validar que solo tenga letras
    if not signo.replace("á","a").replace("é","e").replace("í","i").replace("ó","o").replace("ú","u").isalpha():
        print("Solo letras bro, nada de símbolos raros")
        continue

    # Validar que exista el signo
    if signo not in signos_validos:
        print("Ese signo no existe bro, intenta de nuevo")
        continue

    # Si pasa todo, salir del ciclo
    break

# Mensajes
if signo == "aries":
    print("Hoy es un buen día para tomar decisiones importantes.")
elif signo == "tauro":
    print("La paciencia te dará grandes recompensas.")
elif signo in ["géminis", "geminis"]:
    print("Un cambio inesperado traerá oportunidades.")
elif signo in ["cáncer", "cancer"]:
    print("Es momento de enfocarte en tu bienestar emocional.")
elif signo == "leo":
    print("Brillarás en todo lo que hagas hoy.")
elif signo == "virgo":
    print("Organiza tus ideas y tendrás éxito.")
elif signo == "libra":
    print("Busca el equilibrio en tus decisiones.")
elif signo == "escorpio":
    print("Tu intuición te guiará correctamente.")
elif signo == "sagitario":
    print("Una aventura puede estar cerca.")
elif signo == "capricornio":
    print("El esfuerzo constante dará frutos.")
elif signo == "acuario":
    print("Ideas nuevas te traerán éxito.")
elif signo == "piscis":
    print("Confía en tus sentimientos.")

print("Realizado por:")
print("Aldo Gael Durán Martínez")
print("Sebastián Alejandro Guerrero")
print("José Santiago Guerrero")
print("Angel Yahel López Zepeda")