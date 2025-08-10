"""Dada una frase u oración encontrar que palabra es la que tiene más
caracteres y cuántos caracteres tiene
Input: “La programación en Python es poderosa”
Output: “programación” – 12 caracteres"""

frase = input("Ingresar frase: ")
sin = frase.split()

sum = 0
val = 0
for i in sin:
    if len(i) > sum:
        sum = len(i)
        val = i

print(f"{val} - {sum} caracteres")



