"""Simula un cajero automático sencillo."""


class SaldoInsuficienteError(Exception):
    """Error cuando no hay saldo suficiente."""


class ImporteNoValidoError(ValueError):
    """Error cuando el importe es cero o negativo."""


saldo = 100.0
opcion = ""

while opcion != "0":
    print("\n1. Ingresar")
    print("2. Retirar")
    print("3. Consultar saldo")
    print("0. Salir")

    opcion = input("Opción: ")

    if opcion == "1" or opcion == "2":
        try:
            importe = float(input("Importe: ").replace(",", "."))

            if importe <= 0:
                raise ImporteNoValidoError(
                    "el importe debe ser mayor que 0"
                )

            if opcion == "1":
                saldo = saldo + importe

            else:
                if importe > saldo:
                    raise SaldoInsuficienteError(
                        f"el saldo es {saldo:.2f} €".replace(".", ",")
                    )

                saldo = saldo - importe

            print("Operación realizada")

        except ImporteNoValidoError as error:
            print("Importe no válido:", error)

        except SaldoInsuficienteError as error:
            print("Saldo insuficiente:", error)

        except ValueError:
            print("Error: el importe se escribe con cifras")

    elif opcion == "3":
        print(f"Saldo: {saldo:.2f} €".replace(".", ","))

    elif opcion == "0":
        print("Gracias por usar el cajero")

    else:
        print("Opción no válida")

# Modificación para comprobar las diferencias con Git