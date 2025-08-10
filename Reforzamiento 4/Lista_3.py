"""Crea una lista vacía, luego ingresa sus valores (10 valores numéricos) y
finalmente muestra la suma y la media de los números ingresado
insertados en la terminal"""

números = []
for i in range(10):
    números.append(int(input("Ingrese un numero: ")))


def suma(lista):
    suma = 0
    for i in range(len(lista)):
        suma += lista[i]
    return suma

def media(lista):
    suma = 0
    for i in range(len(lista)):
        suma += lista[i]
    suma /= len(lista)
    return suma

suma = suma(números)
media = media(números)

print(f"la lista {números} tiene una suma {suma} y media {media}")