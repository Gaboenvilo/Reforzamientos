"""Agrega un nuevo key llamado “dni” con su respectivo valor y luego mostrar
el valor del salario y DNI en consola. También elimina el key edad de tu
diccionario, incluyendo su valor. Mostrar finalmente el diccionario
actualizado."""

diccionario = {"nombre": "Gabriel","edad":20, "salario":1000}


diccionario['dni'] = "777066767"

print(f"valor de dni: {diccionario['dni']}")
print(f"valor de salario: {diccionario['salario']}")

del diccionario["edad"]

print(f"lista actualizada: {diccionario}")

