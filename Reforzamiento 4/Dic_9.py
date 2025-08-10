"""Una empresa desea gestionar las facturas pendientes que tiene por pagar,
para esto se creará un diccionario donde tendrá por key el número de factura
“00054” y su value será el coste de la factura. El programa tendrá la opción
de pedir nueva factura (por consola) que se agregará al diccionario. Cada vez
que el área de contabilidad pague una factura se pedirá el número de factura
que fue cancelada, si existe mostrar un mensaje donde indicará “La factura
ya está cancelada” caso contrario “El número de factura no existe”

Considerar que cada vez que se realice algún pago o ingreso de una nueva
factura se mostrará inmediatamente al diccionario actualizado."""

diccionario = {"0054": 4000}

boo = input("Nueva factura por pagar y/n: ")

while boo != "n":
    num = input("Ingrese el numero de factura: ")
    monto = int(input("Ingrese el monto de la factura: "))
    diccionario[num] = monto
    print(f"Facturas pendientes {diccionario}")
    boo = input("Nueva factura por pagar y/n: ")

boo = input("Nueva factura por cancelar y/n: ")
while boo != "n":
    num = input("Ingrese el numero de factura: ")
    if num in sorted(diccionario):
        del diccionario[num]
        print(f"Facturas pendientes {diccionario}")
    else:
        print("El numero no existe")
    boo = input("Nueva factura por pagar y/n: ")
print("gracias")

