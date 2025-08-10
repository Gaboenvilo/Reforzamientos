"""Pedir dos números positivos mediante terminal al usuario. Mostrar
como salida el número cuya sumatoria de dígitos es el mayor y los números
cuya sumatoria de dígitos es menor que 10. Utilizar una o más funciones, según
sea conveniente."""



def mayor(a: str, b: str):
    suma_a = 0
    for i in a:
        suma_a += int(i)
    suma_b = 0
    for i in b:
        suma_b += int(i)
    if suma_a > suma_b:
        return a
    if suma_a < suma_b:
        return b

def menos(a: str, b: str):
    lista = []
    suma_a = 0
    for i in a:
        suma_a += int(i)
    if suma_a < 10:
        lista.append(a)
    suma_b = 0
    for i in b:
        suma_b += int(i)
    if suma_b < 10:
        lista.append(b)
    return lista

primera = input("Ingresa un número válido: ")
segunda = input("Ingresa un número válido: ")

print(mayor(primera, segunda))
if menos(primera, segunda) != []:
    for i in range(len(menos(primera, segunda))):
        print(menos(segunda, primera)[i])








