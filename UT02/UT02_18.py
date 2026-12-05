"""Muestra la temperatura mínima."""

# TABLA DE TRAZA DEL PROGRAMA ORIGINAL
#
# Número de días: 3
# Temperaturas: 12, 9 y 15
#
# Vuelta | dia | temperatura | minima
# -------|-----|-------------|-------
# 1      | 1   | 12          | 0
# 2      | 2   | 9           | 0
# 3      | 3   | 15          | 0
#
#
# EXPLICACIÓN DEL ERROR:
#
# El error está en inicializar minima con 0.
# Como las temperaturas son mayores que 0,
# nunca se cumple la condición temperatura < minima.
# Por eso el programa muestra 0 aunque ninguna
# temperatura tenga ese valor.
#
# CORRECCIÓN:
#
# Inicializamos minima con infinito positivo.
# Así, la primera temperatura siempre será menor
# y se guardará como temperatura mínima.


dias = int(input("Número de días: "))

minima = float("inf")
dia = 1

while dia <= dias:
    temperatura = float(input(f"Día {dia}: "))
    if temperatura < minima:
        minima = temperatura
    dia += 1

print("Temperatura mínima:", minima)


# CASOS DE PRUEBA
#
# Caso 1: El programa original funcionaba.
# Entradas: 3 días, temperaturas -2, -5 y -1.
# Resultado corregido: Temperatura mínima: -5.0
#
# Caso 2: El programa original mostraba un resultado incorrecto.
# Entradas: 3 días, temperaturas 12, 9 y 15.
# Resultado corregido: Temperatura mínima: 9.0
