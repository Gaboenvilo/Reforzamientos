"""Convertir tu diccionario a una lista y mostrar en consola el tipo de datos
final que tienes."""

diccionario = {"nombre": "Gabriel","edad":20, "salario":1000}

diccionario['dni'] = "777066767"

print(f"valor de dni: {diccionario['dni']}")
print(f"valor de salario: {diccionario['salario']}")

del diccionario["edad"]

print(f"lista actualizada: {diccionario}")

lista = list(diccionario.values())

for i in lista:
    print(f"{i} es ", type(i))
