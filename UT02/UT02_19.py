
"""Menú para convertir unidades de longitud y temperatura.

Conversiones:
- Kilómetros a millas y millas a kilómetros.
- Grados Celsius a Fahrenheit y Fahrenheit a Celsius.

Uso:
Ejecutar el módulo y seleccionar una opción del menú.
Introducir los valores numéricos con punto o coma decimal.

Equivalencias:
1 km = 0,621371 millas.
°F = °C * 9 / 5 + 32.
°C = (°F - 32) * 5 / 9.
"""

FACTOR_MILLAS = 0.621371


def leer_numero(mensaje):
    """Solicita un número y repite la petición si el valor no es válido."""
    while True:
        try:
            return float(input(mensaje).replace(",", "."))
        except ValueError:
            print("Valor no válido. Introduce un número.")


def mostrar_menu():
    """Muestra las opciones disponibles del menú."""
    print("1. Kilómetros a millas")
    print("2. Millas a kilómetros")
    print("3. Grados Celsius a Fahrenheit")
    print("4. Grados Fahrenheit a Celsius")
    print("0. Salir")


def main():
    """Ejecuta el menú hasta que se selecciona la opción de salida."""
    opcion = ""

    # El bucle continúa mientras el usuario no elija la opción 0.
    while opcion != "0":
        mostrar_menu()
        opcion = input("Opción: ")

        match opcion:
            case "1":
                kilometros = leer_numero("Kilómetros: ")
                millas = kilometros * FACTOR_MILLAS
                resultado = f"{millas:.2f}".replace(".", ",")
                print(f"{kilometros:.2f}".replace(".", ","),
                      f"km = {resultado} millas")

            case "2":
                millas = leer_numero("Millas: ")
                kilometros = millas / FACTOR_MILLAS
                resultado = f"{kilometros:.2f}".replace(".", ",")
                print(f"{millas:.2f}".replace(".", ","),
                      f"millas = {resultado} km")

            case "3":
                celsius = leer_numero("Grados Celsius: ")
                fahrenheit = celsius * 9 / 5 + 32
                resultado = f"{fahrenheit:.2f}".replace(".", ",")
                print(f"{celsius:.2f}".replace(".", ","),
                      f"°C = {resultado} °F")

            case "4":
                fahrenheit = leer_numero("Grados Fahrenheit: ")
                celsius = (fahrenheit - 32) * 5 / 9
                resultado = f"{celsius:.2f}".replace(".", ",")
                print(f"{fahrenheit:.2f}".replace(".", ","),
                      f"°F = {resultado} °C")

            case "0":
                print("Fin del programa")

            case _:
                print("Opción no válida")


if __name__ == "__main__":
    # Muestra la documentación del módulo.
    help(__name__)
    main()
