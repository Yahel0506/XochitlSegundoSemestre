# Programa 30
# Enunciado: realizar un programa que integre el programa 27, 28 y 29 que hasta al final imprima la calificacion de cada examen y si esta aprobado o reprobadoen cada una debera tambien imprimircuantos examanes reprobo y cuantos acreditoy el promedio de los 3 exxamenes
# Alumnos:
# Aldo Gael Durán Martínez
# José Santiago Guerrero
# Sebastián Alejandro Guerrero
# Angel Yahel López Zepeda
# Centro de Bachillerato Tecnológico industrial y de servicios No. 226
# 2°A Programación con Python

import Prog27_11
import Prog28_11
import Prog29_11

programmingScore = Prog27_11.runTest(Prog27_11.programmingTest, Prog27_11.programmingAnswers)

socialsScore = Prog27_11.runTest(Prog28_11.socialsTest, Prog28_11.socialsAnswers)

englishScore = Prog27_11.runTest(Prog29_11.englishTest, Prog29_11.englishAnswers)

print(f"Tu puntaje del exámen de programación es: {programmingScore}")
print(f"Tu puntaje del exámen de ciencias sociales es: {socialsScore}")
print(f"Tu puntaje del exámen de inglés es: {englishScore}")

totalScore = programmingScore + socialsScore + englishScore
promedio = totalScore / 3

print("Tu promedio total es: ", promedio)

if (promedio >= 3):
    print("Estás aprobado")
else:
    print("Estás reprobado")

for name in [
    "Aldo Gael Durán Martínez",
    "Angel Yahel López Zepeda",
    "Sebastián Alejandro Guerrero",
    "José Santiago Guerrero" ]:
    print(name)