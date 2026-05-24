# Programa 31
# Enunciado:realice un programa que realice un test que aplique contadores (mayoria de valores)
# Alumnos:
# Aldo Gael Durán Martínez
# José Santiago Guerrero
# Sebastián Alejandro Guerrero
# Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python


def test():

    a = 0
    b = 0
    c = 0

    print("TEST DE PERSONALIDAD")

    preguntas = [
        ("¿Qué prefieres hacer?",
         "a) Leer", "b) Salir", "c) Jugar videojuegos"),

        ("¿Qué te gusta más?",
         "a) Estudiar", "b) Deportes", "c) Tecnología"),
        ("¿Cómo eres?",
         "a) Tranquilo", "b) Social", "c) Creativo")
    ]


    for opcion in preguntas:
        print(opcion[0])
        print(opcion[1])
        print(opcion[2])
        print(opcion[3])


        while True:
            r = input("Respuesta (a/b/c): ").lower()
            if r in ["a", "b", "c"]:
                break
            else:
                print(" Respuesta inválida. Intenta con a, b o c.")


        if r == "a":
            a += 1
        elif r == "b":
            b += 1
        elif r == "c":
            c += 1

        print()


    print("RESULTADO")
    if a > b and a > c:
        print("Eres una persona relajada")
    elif b > a and b > c:
        print("Eres una persona con mas energia")
    elif c > a and c > b:
        print("Eres una persona con mucha creatividad")
    else:
        print("eres un combinado")


test()

for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)