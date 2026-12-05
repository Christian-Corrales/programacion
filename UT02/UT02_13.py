"""Lee tres notas válidas y calcula su media."""


def leer_nota():
    """Pide una nota hasta que es válida y la devuelve."""

    valido = False

    while not valido:
        texto = input("Nota (0-10): ")

        try:
            nota = float(texto.replace(",", "."))

            if nota >= 0 and nota <= 10:
                valido = True
            else:
                print("La nota debe estar entre 0 y 10.")

        except ValueError:
            print(texto, "no es un número.")

    return nota


# Programa principal: lee las tres notas y muestra la media

print("Notas de las tres actividades")

nota1 = leer_nota()
nota2 = leer_nota()
nota3 = leer_nota()

media = (nota1 + nota2 + nota3) / 3

print(f"Nota media: {media:.2f}".replace(".", ","))
