"""Muestra los números primos y calcula las cifras de un número."""

# Parte A. Números primos

n = int(input("Primos hasta: "))

for numero in range(2, n + 1):
    es_primo = True
    divisor = 2

    while divisor * divisor <= numero and es_primo:
        if numero % divisor == 0:
            es_primo = False
        else:
            divisor += 1

    if es_primo:
        print(numero, end=" ")

print()


# Parte B. Suma de dígitos

numero = int(input("Número entero positivo: "))

cifras = 0
suma = 0
numero_original = numero

while numero > 0:
    digito = numero % 10
    suma = suma + digito
    cifras = cifras + 1
    numero = numero // 10

print(numero_original, "tiene", cifras, "cifras, que suman", suma)
