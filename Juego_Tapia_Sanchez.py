# Juego: Laberinto - Proyecto integrador
# Integrantes: Tapia Hernandez Jesus Adrian, Maria Jose Sanchez Carrillo
# Fecha: 29/11/2026
import turtle
import random


def crear_laberinto():

    laberinto = [
        [".", ".", ".", "x", "."],
        ["#", "#", ".", "#", "."],
        [".", ".", ".", "#", "x"],
        [".", "#", "x", ".", "."],
        [".", ".", ".", ".", "E"]
    ]

    return laberinto


def mostrar_reglas():

    print("\n===== LABERINTO - PROYECTO INTEGRADOR =====")
    print("Bienvenido a la mazmorra.")
    print("El objetivo será encontrar la salida.")

    print("\nControles:")
    print("W = Arriba")
    print("S = Abajo")
    print("A = Izquierda")
    print("D = Derecha")

    print("\nSimbolos del mapa:")
    print("P = Jugador")
    print("# = Pared")
    print(". = Camino")
    print("E = Salida")
    print("x = Trampa")

    print("\nTodavia no hay movimiento del jugador:")

def mostrar_laberinto(matriz, fila_jugador, columna_jugador):

    print("\n===== MAPA DEL LABERINTO =====")

    for fila in range(len(matriz)):
        for columna in range(len(matriz[fila])):

            if fila == fila_jugador and columna == columna_jugador:
                print("P", end=" ")
            else:
                print(matriz[fila][columna], end=" ")

        print()

    return True

def validar_opcion(opcion):
    if opcion in ["1", "2", "3"]:
        return True
    else:
        return False


def jugar():

    matriz = crear_laberinto()

    # Posición inicial del jugador
    fila = 0
    columna = 0

    # Variables de la partida
    vidas = 3
    puntos = 0
    turnos = 0

    # Estado del juego
    jugando = True

    mensaje = random.choice([
        "Escapa del misterioso laberinto."
    ])

    print(mensaje)

    # Ciclo principal del juego
    while jugando:

        mostrar_laberinto(matriz, fila, columna)

        print("\n===== ESTADO DEL JUGADOR =====")
        print("Vidas:", vidas)
        print("Puntaje:", puntos)
        print("Turnos:", turnos)

        print("\n¿Qué deseas hacer?")
        print("W = Arriba")
        print("S = Abajo")
        print("A = Izquierda")
        print("D = Derecha")
        print("Q = Salir de la partida")

        movimiento = input("\nIntroduce una opción: ").strip().lower()

        if movimiento == "q":
            jugando = False

        elif movimiento in ["w", "a", "s", "d"]:
            print("\n.")

        else:
            print("\nOpción incorrecta. Intenta nuevamente.")

    print("\nHas salido de la partida.")
    print("Puntaje actual:", puntos)
    print("Turnos realizados:", turnos)

    return True

def main():

    print("\n==============================")
    print("LABERINTO - PROYECTO INTEGRADOR")
    print("==============================")

    while True:

        print("\n1. Iniciar partida")
        print("2. Mostrar reglas")
        print("3. Salir")

        opcion = input("\nSelecciona una opción: ").strip()

        if not validar_opcion(opcion):
            print("Opción no válida. Introduce 1, 2 o 3.")
            continue

        if opcion == "1":
            jugar()

        elif opcion == "2":
            mostrar_reglas()

        elif opcion == "3":
            print("\nGracias por jugar.")
            break

ventana = turtle.Screen()
ventana.title("Laberinto")


# Ejecutar el programa
if __name__ == "__main__":
    main()