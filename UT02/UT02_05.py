"""Lee números hasta introducir un 0 y calcula sus resultados."""

numero = int(input("Número (0 para terminar): "))

cantidad = 0
suma = 0
positivos = 0

while numero != 0:
    cantidad = cantidad + 1
    suma = suma + numero

    if numero > 0:
        positivos = positivos + 1

    numero = int(input("Número (0 para terminar): "))

print("Números leídos:", cantidad)
print("Suma:", suma)
print("Positivos:", positivos)

# Si el primer número es 0, el while no se ejecuta y los resultados son 0.
