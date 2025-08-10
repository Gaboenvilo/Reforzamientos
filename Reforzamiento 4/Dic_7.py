"""Realizar un programa donde se ingresarán por consola los nombres de los
alumnos (indicar previamente la cantidad de alumnos a ingresar) de un curso
y las notas de c/u. Guardarás la información en un diccionario donde las claves
serán los nombres de c/u de estos alumnos y sus valores serán las notas de
esto alumnos.Finalmente mostrarás los alumnos con sus notas en un mensaje similar a
“Pedro tiene la nota de 15” y también la media de todas las notas."""

notas = {}

num = int(input("número de estudiantes: "))

for i in range(num):
    estudiante = input("nombre de estudiante: ")
    nota = int(input("nota de estudiante:"))
    notas[estudiante] = nota

media = 0
for i in notas.keys():
    print(f"{i} tiene la nota de {notas[i]}")
    media += notas[i]

media /= num
print(f"la media de los alumnos es: {media}")