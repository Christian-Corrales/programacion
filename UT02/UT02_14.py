"""UT02_A14. Orden de los mensajes."""


# PROGRAMA 1

# Predicción:
# Dividiendo entre 2
# Resultado: 5
# Fin del intento
# Dividiendo entre 1
# Resultado: 10
# Fin del intento
# Dividiendo entre 0
# No se puede dividir entre 0
# Fin del intento

for divisor in range(2, -1, -1):
    try:
        print("Dividiendo entre", divisor)
        resultado = 10 // divisor
    except ZeroDivisionError:
        print("No se puede dividir entre 0")
    else:
        print("Resultado:", resultado)
    finally:
        print("Fin del intento")

# La salida real coincide con la predicción.


# PROGRAMA 2

# Predicción:
# Inverso de 4 = 0.25
# x no es una cifra
# El 0 no tiene inverso
# Fin

for caracter in "4x0":
    try:
        numero = int(caracter)
        print("Inverso de", numero, "=", 1 / numero)
    except ValueError:
        print(caracter, "no es una cifra")
    except ZeroDivisionError:
        print("El 0 no tiene inverso")

print("Fin")

# La salida real coincide con la predicción.


# PROGRAMA 3

# Predicción:
# Inicio
# Bloque finally
# Fin del programa

texto = "12"

try:
    print("Inicio")
    total = texto + 5
    print("Total:", total)
except ValueError:
    print("Valor no válido")
finally:
    print("Bloque finally")

print("Fin del programa")

# La salida real es diferente:
# Aparece un TypeError y no se muestra "Fin del programa".
# Esto ocurre porque se intenta sumar un texto y un número.
# El except no captura este tipo de error.
