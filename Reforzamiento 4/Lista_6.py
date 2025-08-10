"""Tiene una lista de invitados que llegaron a una boda de acuerdo a su orden
de llegada:
guests = [“Ana”, “Katherine”, “Pedro”, “Luis”, “Raúl”, “Fiorella”, “Miguel”]
Se requiere reorganizar esta lista.
Primero los que tienen número impar y en el orden que fueron llegando
Segundo las personas que tienen número par de letras
Input: [“Ana”, “Pedro”, “Raúl”, “Fiorella”, “Katherine”, “Miguel”, “Luis”]
Output: [“Ana”, “Pedro”, ”Katherine”, “Raúl”, “Fiorella”, “Miguel”, “Luis”]"""

guests = ["Ana", "Pedro", "Raúl", "Fiorella", "Katherine", "Miguel", "Luis"]
guests_copy= []

count = []
for i in range(len(guests)):
    if len(guests[i])%2 != 0:
        guests_copy.append(guests[i])
    else:
        count.append(i)

for i in count:
    guests_copy.append(guests[i])

print(f"lista original: {guests}")
print(f"lista actualizada: {guests_copy}")