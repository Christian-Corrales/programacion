"""Juego de piedra, papel o tijera contra el ordenador."""

import random

PIEDRA = 1
PAPEL = 2
TIJERA = 3

victorias_usuario = 0
victorias_ordenador = 0

while victorias_usuario < 3 and victorias_ordenador < 3:
    usuario = int(input("1. Piedra 2. Papel 3. Tijera: "))

    while usuario < 1 or usuario > 3:
        usuario = int(input("Elige 1, 2 o 3: "))

    ordenador = random.randint(1, 3)

    match ordenador:
        case 1:
            print("El ordenador saca piedra.")
        case 2:
            print("El ordenador saca papel.")
        case 3:
            print("El ordenador saca tijera.")

    if usuario == ordenador:
        print("Empate: se repite la partida.")

    elif (usuario == PIEDRA and ordenador == TIJERA
          or usuario == PAPEL and ordenador == PIEDRA
          or usuario == TIJERA and ordenador == PAPEL):
        print("Ganas esta partida.")
        victorias_usuario += 1

    else:
        print("Gana el ordenador.")
        victorias_ordenador += 1

    print("Marcador (tú - ordenador):",
          victorias_usuario, "-", victorias_ordenador)

if victorias_usuario == 3:
    print("¡Has ganado la serie!")
else:
    print("¡Ha ganado el ordenador!")
