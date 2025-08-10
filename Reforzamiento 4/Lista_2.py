"""Crear un programa en Python donde tendrás una lista con 6 departamentos,
el programa te pedirá ingresar 2 departamentos el cual el segundo
departamento que ingreses sustituirá al primero de la lista."""

departamentos = ["Ucayali", "Cuzco", "Ayacucho", "Madre de Dios", "Amazonas", "Lima"]

departamento_1=input("Ingrese el nombre del departamento: ")
departamento_2=input("Ingrese el nombre del departamento: ")

print(f"mi antigua lista: {departamentos}")

departamentos.pop(1)
departamentos.insert(1,departamento_2)

print(f"mi nueva lista: {departamentos}")
