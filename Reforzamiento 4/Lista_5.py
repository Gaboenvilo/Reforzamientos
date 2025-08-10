"""Ingresar por consola el tamaño de una lista, luego empezarás a ingresar los
datos mediante consola también (5 compañías relacionadas con al mundo de
TI) y harás una copia donde adrede agregarás nombres que estarán
repetidos (mediante consola) para que finalmente muestres otra lista donde
solo se mostrará los nombres no repetidos y también te mostrará la lista
inicial"""

tamaño = int(input("Tamaño de lista: "))
lista = []
for i in range(5):
    lista.append(input("Ingresar compañía relacionado con el mundo TI: "))

lista_copia = lista.copy()

if tamaño < 5:
    for i in range(5-tamaño):
        hola = input("Ingresar compañía relacionado con el mundo TI: ")
        if lista_copia.count(hola) == 0:
            lista_copia.append(hola)
    print(f"lista original: {lista}")
    print(f"Lista actualizada: {lista_copia}")

elif tamaño > 5:
    for i in range(tamaño-5):
        hola = input("Ingresar compañía relacionado con el mundo TI: ")
        if lista_copia.count(hola) == 0:
            lista_copia.append(hola)
    print(f"lista original: {lista}")
    print(f"Lista actualizada: {lista_copia}")
else:
    print(f"lista original: {lista}")
    print(f"Lista actualizada: {lista_copia}")

