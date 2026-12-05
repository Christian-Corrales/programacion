"""Juego para adivinar un número secreto."""

import random

MAX_INTENTOS = 7

numero_secreto = random.randint(1, 100)
intentos = 0
acertado = False

while intentos < MAX_INTENTOS and not acertado:
    numero = int(input("Adivina el número (1-100): "))
    intentos = intentos + 1

    if numero == numero_secreto:
        acertado = True
    elif numero < numero_secreto:
        print("El número secreto es mayor.")
    else:
        print("El número secreto es menor.")

if acertado:
    print("¡Has acertado en", intentos, "intentos!")
else:
    print("No has acertado. El número era", numero_secreto)
