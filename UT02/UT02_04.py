"""Suma los números pares y cuenta las vocales de un texto."""

VOCALES = "aeiouáéíóúüAEIOUÁÉÍÓÚÜ"

n = int(input("n: "))

suma_while = 0
contador = 2

while contador <= n:
    suma_while = suma_while + contador
    contador = contador + 2

print("Suma de los pares (while):", suma_while)

suma_for = 0

for numero in range(2, n + 1, 2):
    suma_for = suma_for + numero

print("Suma de los pares (for):", suma_for)

texto = input("Texto: ")
vocales = 0

for letra in texto:
    if letra in VOCALES:
        vocales = vocales + 1

print("Vocales:", vocales)
