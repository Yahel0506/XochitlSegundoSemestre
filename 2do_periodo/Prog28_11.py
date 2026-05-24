# Programa 28
# Enunciado: Realizar un programa que realice un examen de ciencias sociales con 5 preguntas
# que aplique los sumadores, imprimir su calificación y si está aprobado o reprobado.
# Alumnos:
    # Aldo Gael Durán Martínez
    # José Santiago Guerrero
    # Sebastián Alejandro Guerrero
    # Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

import Prog27_11

socialsTest = {
    "¿Qué es la democracia?": [
        "a) Un sistema de gobierno donde el poder reside en el pueblo",
        "b) Un sistema donde una sola persona toma todas las decisiones",
        "c) Una organización económica basada en el trueque",
        "d) Un conflicto armado entre dos o más naciones"
    ],
    "¿Cuál es la función principal de la Constitución?": [
        "a) Regular únicamente el precio de la canasta básica",
        "b) Establecer las leyes fundamentales y proteger los derechos de los ciudadanos",
        "c) Organizar eventos deportivos a nivel nacional",
        "d) Funcionar como un manual de instrucciones para empresas privadas"
    ],
    "¿Qué estudia la Sociología?": [
        "a) El comportamiento de los astros y los planetas",
        "b) La composición química de los suelos urbanos",
        "c) El comportamiento, origen y desarrollo de las sociedades humanas",
        "d) El diseño y construcción de infraestructuras digitales"
    ],
    "¿Qué significan los Derechos Humanos?": [
        "a) Beneficios que solo tienen los ciudadanos con mayoría de edad",
        "b) Reglas que solo aplican en tiempos de guerra",
        "c) Derechos inherentes a todos los seres humanos, sin distinción alguna",
        "d) Un conjunto de leyes que solo deben seguir los políticos"
    ],
    "¿Qué es la globalización?": [
        "a) Un proceso de aislamiento total de las naciones",
        "b) El estudio de los globos terráqueos en la educación",
        "c) La integración e interacción económica, social y cultural a nivel mundial",
        "d) Una técnica de cultivo utilizada en el sector agrícola"
    ]
}

socialsAnswers = ["a", "b", "c", "c", "c"]

if __name__ == "__main__":
    Prog27_11.runTest(socialsTest, socialsAnswers)

for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)