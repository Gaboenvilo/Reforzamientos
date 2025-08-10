# Ingreso de datos
num1 = float(input("Ingrese el primer número: "))
num2 = float(input("Ingrese el segundo número: "))

# Convertir a enteros
num1_entero = int(num1)
num2_entero = int(num2)

# Verificar si es múltiplo
if num2_entero != 0:
    if num1_entero % num2_entero == 0:
        print(f"{num1_entero} es múltiplo de {num2_entero}")
    else:
        print(f"{num1_entero} NO es múltiplo de {num2_entero}")
else:
    print("No se puede dividir entre cero")
