"""Ingresar por consola 4 números mediante consola, crear un diccionario
donde los ‘key’ serán los números indicados y los valores serán los cubos de
las estos keys. Mostrar finalmente este diccionario."""
diccionario = {}
for i in range(4):
    num = int(input("Ingrese número: "))
    diccionario[num] = num**3

print(diccionario)