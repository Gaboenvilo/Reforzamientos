# Datos
nombre = input("Ingrese el nombre: ")
peso = float(input("Ingrese el peso en kg: "))
altura = float(input("Ingrese la altura en metros: "))

# Fórmula del IMC
imc = peso / (altura ** 2)

# Mostrar resultado
print(f"{nombre} tiene un IMC de {imc:.2f}")
