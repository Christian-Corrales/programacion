"""Casos de prueba del menú de conversión de unidades."""

# Tabla de casos de prueba:
#
# Caso | Entradas  | Salida esperada       | Salida obtenida       | Correcto
# 1    | 1, 42,195 | 26,22 millas          | 26,22 millas          | Sí
# 2    | 2, 10     | 16,09 km              | 16,09 km              | Sí
# 3    | 3, -40    | -40,00 °F             | -40,00 °F             | Sí
# 4    | 3, 100    | 212,00 °F             | 212,00 °F             | Sí
# 5    | 4, 32     | 0,00 °C               | 0,00 °C               | Sí
# 6    | 4, 212    | 100,00 °C             | 100,00 °C             | Sí
# 7    | 0        | Fin del programa      | Fin del programa      | Sí
# 8    | 5        | Opción no válida      | Opción no válida      | Sí
# 9    | a        | Opción no válida      | Opción no válida      | Sí
# 10   | vacío    | Opción no válida      | Opción no válida      | Sí
# 11   | 1, texto  | Valor no válido       | Valor no válido       | Sí
# 12   | 2, -5    | -8,05 km              | -8,05 km              | Sí
# 13   | 1, 0     | 0,00 millas           | 0,00 millas           | Sí
# 14   | 3, 25.5  | 77,90 °F              | 77,90 °F              | Sí


FACTOR_MILLAS = 0.621371

opcion = ""

while opcion != "0":
    print()
    print("1. Kilómetros a millas")
    print("2. Millas a kilómetros")
    print("3. Grados Celsius a Fahrenheit")
    print("4. Grados Fahrenheit a Celsius")
    print("0. Salir")

    opcion = input("Opción: ")

    try:
        match opcion:
            case "1":
                kilometros = float(input("Kilómetros: ").replace(",", "."))
                millas = kilometros * FACTOR_MILLAS
                print(
                    f"{kilometros:.2f} km = {millas:.2f} millas"
                    .replace(".", ",")
                )

            case "2":
                millas = float(input("Millas: ").replace(",", "."))
                kilometros = millas / FACTOR_MILLAS
                print(
                    f"{millas:.2f} millas = {kilometros:.2f} km"
                    .replace(".", ",")
                )

            case "3":
                celsius = float(input("Grados Celsius: ").replace(",", "."))
                fahrenheit = celsius * 9 / 5 + 32
                print(
                    f"{celsius:.2f} °C = {fahrenheit:.2f} °F"
                    .replace(".", ",")
                )

            case "4":
                fahrenheit = float(input("Grados Fahrenheit: ").replace(",", "."))
                celsius = (fahrenheit - 32) * 5 / 9
                print(
                    f"{fahrenheit:.2f} °F = {celsius:.2f} °C"
                    .replace(".", ",")
                )

            case "0":
                print("Fin del programa")

            case _:
                print("Opción no válida")

    except ValueError:
        print("Valor no válido")