"""Muestra el mayor de tres números y comprueba su paridad."""

primer_numero = int(input("Primer número: "))
segundo_numero = int(input("Segundo número: "))
tercer_numero = int(input("Tercer número: "))

if primer_numero >= segundo_numero and primer_numero >= tercer_numero:
    mayor = primer_numero
elif segundo_numero >= primer_numero and segundo_numero >= tercer_numero:
    mayor = segundo_numero
else:
    mayor = tercer_numero

print("El mayor es", mayor)

if mayor % 2 == 0:
    print(mayor, "es par")
else:
    print(mayor, "es impar")

if mayor % 5 == 0:
    print(mayor, "es múltiplo de 5")
else:
    print(mayor, "no es múltiplo de 5")