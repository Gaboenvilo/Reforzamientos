"""Crear una agenda basada en un diccionario donde los key serán los nombres
de las personas y sus “values” serán los números de teléfono de c/u.
Ingresarás por consola el nombre y el número de cada persona que serán
registrados en la agenda.
El programa también te permitirá buscar por nombre en el diccionario en caso
no exista mostrar un mensaje de “No se encuentra registrado en la agenda”"""

num = int(input("Ingresar numero de personas a agendar: "))

diccionario = {}

for i in range(num):
    nombre = input("Ingresar nombre: ")
    numero = int(input("Ingresar numero telefónico: "))
    while numero < 90000000 and numero > 999999999 :
        print("número invalido")
        numero = int(input("Ingresar número telefónico: "))
    diccionario[nombre] = numero

num = (input("¿Quiéres revisar tus contactos? y/n: "))

if num == "y":
    sum = 0
    nom = input("Ingresar nombre: ")
    for i in sorted(diccionario):
        if i == nom:
            print(diccionario[i])
            sum += 1
    if sum == 0:
        print(f"{nom} mo se encuentra registrado en la agenda")
if num == "n":
    print("oka")