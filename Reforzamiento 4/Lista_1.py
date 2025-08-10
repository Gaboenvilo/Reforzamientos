"""Escribir un programa donde ingresarás el tamaño de la lista mediante
consola, este tamaño servirá para ingresar una cantidad X de nombres de
alumnos. Ingresarás los nombres mediante consola también."""

"""Se quiere mostrar finalmente el tamaño de la lista y todos los nombres de
la lista que fueron ingresados."""

num = int(input("Cuántos nombres vas a ingresar: "))
nombres = []
for i in range(num):
    nombres.append(input("Ingresar nombre: "))

print("tamaño de la lista", len(nombres))
print("nombres: ")
for nombre in nombres:
    print(f"{nombre}")



