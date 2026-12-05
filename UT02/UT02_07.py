"""Dibuja un triángulo y muestra las tablas de multiplicar."""

altura = int(input("Altura del triángulo: "))

# Parte A. Triángulo de asteriscos
for fila in range(1, altura + 1):
    for columna in range(fila):
        print("*", end="")
    print()

# Parte B. Tablas de multiplicar
for tabla in range(1, 11):
    print("Tabla del", tabla)

    for numero in range(1, 11):
        resultado = tabla * numero
        print(f"{tabla:2} x {numero:2} = {resultado:3}")

    print()
