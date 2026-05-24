# Programa 27
# Enunciado: Realizar un programa que realice un examen de programación de 5 preguntas que
# aplique los contadores, imprimir su calificación y si está aprobado o reprobado.
# Alumnos:
    # Aldo Gael Durán Martínez
    # José Santiago Guerrero
    # Sebastián Alejandro Guerrero
    # Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python


# ----------------------------------------------------------------------- #
#----------------------- VALIDAR DATOS DE ENTRADA ----------------------- #
# ----------------------------------------------------------------------- #

def validatedAnswerInput(inputText: str):
    answer = input(inputText)

    if answer.lower() in ["a", "b", "c", "d"]:
        return answer.lower()
    else:
        print("Respuesta no válida, intente de nuevo.")
        return "0"


# ----------------------------------------------------------------------- #
#----------------------------- EJECUTAR TEST ---------------------------- #
# ----------------------------------------------------------------------- #

def runTest(test, answers):
    score = 0

    for question, options in test.items():
        while True:
            print(question)
            for option in options:
                print(option)

            answer = validatedAnswerInput("Ingrese su respuesta (a, b, c o d): ")

            if answer != "0":
                break

        if answer == answers[list(test.keys()).index(question)]:
            score += 1

    print(f"Tu calificación es: {score}/5")

    if score >= 3:
        print("¡Felicidades! Estás aprobado.")
    else:
        print("Lo siento, estás reprobado.")

    retry = input("¿Deseas intentar el examen nuevamente? (y/n): ")
    if retry.lower() == "y":
        runTest(test, answers)

    return score


# ------------------------------------------------------------------------------------ #
# ----------------------- DEFINICIÓN DE PREGUNTAS Y RESPUESTAS ----------------------- #
# ------------------------------------------------------------------------------------ #

programmingTest = {
    "¿Qué es una variable?": [
        "a) Un espacio en memoria para almacenar datos",
        "b) Un bloque de código que se ejecuta al ser llamado",
        "c) Un tipo de dato que representa un valor verdadero o falso",
        "d) Un operador que realiza una operación matemática"
    ],
    "¿Cuál es la función de un bucle?": [
        "a) Almacenar datos en una estructura de datos",
        "b) Repetir un bloque de código mientras se cumpla una condición",
        "c) Definir una función que se puede llamar posteriormente",
        "d) Realizar una operación matemática"
    ],
    "¿Qué es validación de datos?": [
        "a) Un proceso para asegurar que los datos ingresados cumplen con ciertos criterios",
        "b) Una función que imprime un mensaje y le pide al usuario ingresar una respuesta",
        "c) Una función que imprime en consola el texto que te pide como parámetro",
        "d) Un bloque de código que se ejecuta mientras una condición se cumpla"
    ],
    "¿Qué es un IDE?": [
        "a) Un identificador único para cada elemento en una estructura de datos",
        "b) Un entorno de desarrollo integrado que proporciona herramientas para programar",
        "c) Un tipo de dato que representa un valor numérico con decimales",
        "d) Un proceso de ejecución crucial para el desarrollo de páginas web"
    ],
    "¿Qué es un error de sintaxis?": [
        "a) Un error que ocurre cuando el programa se ejecuta y encuentra un problema lógico",
        "b) Un error que ocurre cuando el programa no puede encontrar un archivo o recurso necesario para su ejecución",
        "c) Un error que ocurre cuando el programa no puede ser interpretado debido a una falta de cumplimiento de las reglas del lenguaje de programación",
        "d) Un error que ocurre cuando el programa se ejecuta y encuentra un problema de memoria"
    ]
}

programmingAnswers = ["a", "b", "a", "b", "c"]


# ------------------------------------------------------------------------------------ #
# ----------------------- MODIFICACIÓN PARA USO GLOBAL ------------------------------- #
# ------------------------------------------------------------------------------------ #

if __name__ == "__main__":
    runTest(programmingTest, programmingAnswers)

for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)
