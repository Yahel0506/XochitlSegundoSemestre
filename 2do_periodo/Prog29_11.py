# Programa 29
# Enunciado: Realizar un programa que realice un examen de inglés que utilice contadores y
# sumadores, realice 2 secciones, en una aplique contadores y en otra sumadores y al final
# imprima el promedio y si está aprobado o reprobado.
# Alumnos:
    # Aldo Gael Durán Martínez
    # José Santiago Guerrero
    # Sebastián Alejandro Guerrero
    # Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

import Prog27_11

englishTest = {
    "Which is the correct form of the verb 'to be' for 'He'?": [
        "a) Am",
        "b) Are",
        "c) Is",
        "d) Be"
    ],
    "What is the past tense of the verb 'Go'?": [
        "a) Goed",
        "b) Gone",
        "c) Went",
        "d) Going"
    ],
    "How do you say 'Hola, ¿cómo estás?' in English?": [
        "a) Hello, what is your name?",
        "b) Hi, how are you?",
        "c) Hey, where are you from?",
        "d) Hello, how old are you?"
    ],
    "Which of these is a 'Possessive Adjective'?": [
        "a) They",
        "b) My",
        "c) Me",
        "d) Us"
    ],
    "What is the opposite of 'Hard'?": [
        "a) Fast",
        "b) Soft",
        "c) Cold",
        "d) Loud"
    ]
}

englishAnswers = ["c", "c", "b", "b", "b"]

if __name__ == "__main__":
    Prog27_11.runTest(englishTest, englishAnswers)

for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)