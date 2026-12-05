"""Ejercicios de bucles sin sentencias de salto."""

# Parte A. Bucle 1: lectura anticipada

CLAVE = "python26"

intentos = 0
texto = input("Contraseña: ")

while texto != CLAVE:
    intentos += 1
    print("Contraseña incorrecta")
    texto = input("Contraseña: ")

intentos += 1
print("Acceso concedido en el intento", intentos)


# Parte A. Bucle 2: while controlado por su condición

numero = int(input("Número (mayor que 1): "))

divisor = 2

while numero % divisor != 0:
    divisor += 1

print("Menor divisor:", divisor)


# Parte B. Predicción de la salida

# Salida prevista:
# 1 3 5 7
# Total: 12
# Consonantes: 5

# Bucle 1
for n in range(1, 8):
    if n % 2 == 0:
        continue
    print(n, end=" ")
print()

# Bucle 2
total = 0
for n in range(1, 6):
    if n == 3:
        continue
    total += n

print("Total:", total)

# Bucle 3
consonantes = 0
for letra in "programa":
    if letra in "aeiou":
        continue
    consonantes += 1

print("Consonantes:", consonantes)

# Diferencias: ninguna. La salida real coincide con la prevista.
