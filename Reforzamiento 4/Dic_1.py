"""Crea correctamente un diccionario con los campos de: nombre, edad, salario
Convierte tu diccionario finalmente a una lista y muestra el resultado en la
terminal."""

diccionario = {"nombre": "Gabriel","edad":20, "salario":1000}

"""con list se vuelve una lista de tuplas"""
"""sin list es una tupla que contiene una lista de tuplas"""
lista = list(diccionario.items())

print(f"Mi diccionario es: {diccionario}")
print(f"Mi lista es: {lista}")