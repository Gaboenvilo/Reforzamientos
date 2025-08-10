"""Crear un diccionario con 6 departamentos del país.
- Borrar cualquier departamento, usando la palabra reservada del.
- Actualizar el penúltimo departamento por otro.

- Comprobar que no existe este departamento borrado dentro del
diccionario."""

diccionario = {"a":"Ucayali", "b":"Cuzco", "c":"Ayacucho", "d":"Madre de Dios", "e":"Amazonas", "f":"Lima"}

del diccionario["a"]

revisar = diccionario["e"]
diccionario["e"] = "Cerro de Pasco"

count = 0
for i in list(diccionario.values()):
    if i == revisar:
        count += 1

if count == 0:
    print(f"el valor se eliminó correctamente")
else:
    print(f"el valor no se eliminó y se repite {count} veces")

print(f"Diccionario final: {diccionario}")