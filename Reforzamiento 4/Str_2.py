"""Crear un programa que cuente cuántas veces aparece cada vocal en la
oración. Ignorar mayúsculas/minúsculas
Input: “Programación en Python”
Output:
a: 2
e: 1
i: 1
o: 2
u: 0
Métodos útiles: lower() y count()"""

frase = input("Introduzca una frase: ")
frase = frase.lower()
hola = frase.count("a")
print("a: ", hola)
hola = frase.count("e")
print("e: ", hola)
hola = frase.count("i")
print("i: ", hola)
hola = frase.count("o")
print("o: ", hola)
hola = frase.count("u")
print("u: ", hola)

