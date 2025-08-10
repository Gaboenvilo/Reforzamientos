"""5. Ingresar el nombre de tu carrera dentro de los valores que tienes en tu
diccionario.
- Mostrar en consola los valores de tu carrera y nombre agregándolos a
una variable c/u"""
diccionario = {"nombre": "Gabriel","edad":20, "salario":1000}

diccionario['carrera'] = "Biología"

nombre = diccionario["nombre"]
carrera = diccionario["carrera"]

print(f"Mi nombre es {nombre} y mi carrera es {carrera}")
