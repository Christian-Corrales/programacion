"""Realiza una operación matemática con dos números."""

primer_numero = float(input("Primer número: ").replace(",", "."))
operacion = input("Operación (+ - * /): ")
segundo_numero = float(input("Segundo número: ").replace(",", "."))

match operacion:
    case "+":
        resultado = primer_numero + segundo_numero
    case "-":
        resultado = primer_numero - segundo_numero
    case "*" | "x":
        resultado = primer_numero * segundo_numero
    case "/":
        if segundo_numero == 0:
            print("No se puede dividir entre 0")
        else:
            resultado = primer_numero / segundo_numero
    case _:
        print("Operación no válida:", operacion)

if operacion in ["+", "-", "*", "x"]:
    print(f"Resultado: {resultado:.2f}".replace(".", ",") + " €")
elif operacion == "/" and segundo_numero != 0:
    print(f"Resultado: {resultado:.2f}".replace(".", ",") + " €")
