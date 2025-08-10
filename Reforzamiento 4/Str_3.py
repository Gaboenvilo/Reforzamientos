"""Pide al usuario que ingrese una frase y una palabra, obtén si la palabra está
dentro de la oración sin importar si está en mayúsculas o minúsculas.
En caso que aparezca, indica la posición del primer carácter en donde
empieza
Input: frase = “Python y sus enormes ventajas”, palabra = “Python”
Output: “Python aparece en la posición 0”
Métodos útiles: lower() y find()"""

frase = input("Ingrese una frase: ").lower()
palabra = input("Ingrese una palabra: ").lower()

pos = frase.find(palabra)

if pos == -1:
    print(f"{palabra.capitalize()} no está en la frase")
if pos != -1:
    print(f"{palabra.capitalize()} aparece en la posición {pos}")
