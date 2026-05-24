# Programa 31
# Enunciado:realice un programa que realice un test donde las respuestas internamente utilicen puntos para cada respuesta (usará sumadores
# buscar tests que usen rangos de valores para evaluar resultados
# Alumnos:
# Aldo Gael Durán Martínez
# José Santiago Guerrero
# Sebastián Alejandro Guerrero
# Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

preguntas = {
    "¿Cuál es la capital de Francia?": {
        "a) Madrid", "b) París", "c) Roma",
    },
    "¿Quién pintó la Mona Lisa?": {
        "a) Vincent van Gogh", "b) Pablo Picasso", "c) Leonardo da Vinci",1
    },
    "¿Cuál es el planeta más grande del sistema solar?": {
        "a) Tierra", "b) Júpiter", "c) Marte",2
    },
    "¿En qué continente está Egipto?": {
        "a) África", "b) Asia", "c) Europa",3},
    "¿Cuántos continentes hay en el mundo?":{
        "a) 5", "b) 6", "c) 7", 3
    },
    "¿Cuál es el océano más grande?":{
        "a) Atlántico", "b) Índico", "c) Pacífico",4},

    "¿Quién escribió 'Don Quijote de la Mancha'?":{
        "a) Gabriel García Márquez", "b) Miguel de Cervantes", "c) Octavio Paz", "b",4},

    "¿Cuál es el idioma más hablado en el mundo?":{
        "a) Inglés", "b) Español", "c) Chino mandarín",5},

    "¿Qué país tiene forma de bota?":{
        "a) España", "b) Italia", "c) Grecia", "b",5},

    "¿Cuál es el metal más abundante en la corteza terrestre?":{
        "a) Hierro", "b) Aluminio", "c) Oro",5}


}

def test():
    puntaje = 0

    for pregunta in preguntas:

        while True:
            print(pregunta)
            opciones = preguntas[pregunta]
            for opcion in opciones:
                print(opcion)

            respuesta = input("Pon tu respuesta entre (a/b/c): ")
            if not respuesta.isalpha():
                print("Respuesta invalida, ingresa una letra")
                continue

            respuesta = respuesta.lower()
            if respuesta in ["a", "b", "c"]:
                for opcion in opciones:
                    if opcion.startswith(respuesta):
                        puntaje += opciones[opcion]
                break
            else:
                print("Respuesta invalida, ingresa una entre (a/b/c)")


    print(f"Tu puntaje es: {puntaje}")

    if puntaje >= 7 and puntaje <= 9:
        print("eres depresivo")
    elif puntaje >= 4 and puntaje <= 6 :
        print("eres otaku")
    else:
        print("eres sociable")

    print('¿Quieres volver a hacer el test? (s/n)')
    if input("") == "s":
        test()
    else:
        print("Eso que")

test()

for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)