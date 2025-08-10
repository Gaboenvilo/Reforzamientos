

"""Tienes una lista con 5 nombres de estudiantes. Crear un programa que te
pedirá ingresar el nombre de un estudiante, la cuál será eliminada de lista
inicial en caso que no exista en la lista mostrar un mensaje donde indique
que no se encuentre en la lista y luego esta será agregada a la lista.
Finalmente mostrar la lista actualizada en consola."""

estudiantes = ["Jaime", "Alberto", "Carlos", "Felipe", "Jorge"]

nuevo = (input("Ingrese nombre: ")).capitalize()


valor = -1
for i in range(len(estudiantes)):
    if estudiantes[i] == nuevo:
        valor = i

if valor == -1:
    print(f"{nuevo} no pertenecia a la lista: {estudiantes}")
    estudiantes.append(nuevo)
    print(f"Lista actualizada: {estudiantes}")
elif valor != -1:
    estudiantes.pop(valor)
    print(f"Lista actualizada: {estudiantes}")