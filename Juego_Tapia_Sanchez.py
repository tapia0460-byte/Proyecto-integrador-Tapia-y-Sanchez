# JUEGO: LABERINTO - PROYECTO INTEGRADOR
# Integrantes: Tapia Hernandez Jesus Adrian, Maria Jose Sanchez Carrillo
# Fecha: 01/12/2026

import random
import turtle

def crear_laberinto():

    laberinto = [
        [".", ".", "T", ".", "O"],
        ["#", ".", "#", "#", "."],
        ["O", ".", ".", "#", "T"],
        [".", "#", "T", ".", "#"],
        [".", ".", ".", ".", ">"]
    ]

    return laberinto

def mostrar_reglas():

    print("\n===== LABERINTO =====")
    print("Debes encontrar la salida.")

    print("\nControles:")
    print("W = Arriba")
    print("S = Abajo")
    print("A = Izquierda")
    print("D = Derecha")
    print("También se pueden utilizar las flechas.")
    print("Q = Cerrar el juego")

    print("\nSímbolos:")
    print("# = Pared")
    print(". = Camino")
    print("O = Objeto")
    print("T = Trampa")
    print("> = Salida")
    print("P = Jugador")


def mostrar_laberinto(matriz, fila_jugador, columna_jugador):

    for fila in range(len(matriz)):

        for columna in range(len(matriz[fila])):

            if fila == fila_jugador and columna == columna_jugador:
                print("P", end=" ")

            else:
                print(matriz[fila][columna], end=" ")

        print()


def mover_jugador(matriz, fila, columna, movimiento):

    nueva_fila = fila
    nueva_columna = columna

    if movimiento == "w":
        nueva_fila -= 1

    elif movimiento == "s":
        nueva_fila += 1

    elif movimiento == "a":
        nueva_columna -= 1

    elif movimiento == "d":
        nueva_columna += 1

    else:
        return fila, columna, False

    if (nueva_fila < 0 or nueva_fila >= len(matriz)
            or nueva_columna < 0
            or nueva_columna >= len(matriz[0])):

        print("No puedes salir de los límites del mapa.")

        return fila, columna, False

    if matriz[nueva_fila][nueva_columna] == "#":

        print("Hay una pared. No puedes pasar.")

        return fila, columna, False

    return nueva_fila, nueva_columna, True


def procesar_casilla(matriz, fila, columna,
                     vidas, puntos, inventario):

    casilla = matriz[fila][columna]

    if casilla == "O":

        print("\nEncontraste un objeto.")

        puntos += 10

        inventario.append("Objeto misterioso")

        matriz[fila][columna] = "."

    elif casilla == "T":

        mensaje = random.choice([
            "Cuidado. Pisaste una trampa.",
            "Una trampa se activó.",
            "Has caído en una trampa."
        ])

        print("\n" + mensaje)

        vidas -= 1

        matriz[fila][columna] = "."

    return vidas, puntos, inventario

def pedir_vidas():

    while True:

        entrada = input(
            "\n¿Cuántas vidas deseas tener? (1-5): "
        ).strip()

        if entrada == "":
            print("No puedes dejar el espacio vacío.")
            continue

        if not entrada.isdigit():
            print("Error: debes introducir un número.")
            continue

        vidas = int(entrada)

        if 1 <= vidas <= 5:
            return vidas

        else:
            print("Elige un número entre 1 y 5.")

TAMANO_CASILLA = 50

pantalla = None
dibujante = None
jugador = None
informacion = None

matriz = []

fila = 0
columna = 0

vidas = 3
puntos = 0
turnos = 0

inventario = []

partida_terminada = False

def dibujar_casilla(x, y, color):

    dibujante.penup()

    dibujante.goto(x, y)

    dibujante.setheading(0)

    dibujante.pendown()

    dibujante.color("black", color)

    dibujante.begin_fill()

    for i in range(4):

        dibujante.forward(TAMANO_CASILLA)

        dibujante.left(90)

    dibujante.end_fill()

    dibujante.penup()

def dibujar_laberinto():

    dibujante.clear()

    colores = {
        "#": "#3B1750",
        ".": "#F0F0F0",
        "O": "#FFCD45",
        "T": "#FF284C",
        ">": "#43FF62"
    }

    for f in range(len(matriz)):

        for c in range(len(matriz[f])):

            x = -125 + c * TAMANO_CASILLA

            y = 125 - f * TAMANO_CASILLA

            simbolo = matriz[f][c]

            color = colores[simbolo]

            dibujar_casilla(x, y, color)

    actualizar_jugador()

    pantalla.update()

def actualizar_jugador():

    x = -100 + columna * TAMANO_CASILLA

    y = 150 - fila * TAMANO_CASILLA

    jugador.penup()

    jugador.goto(x, y)

def actualizar_informacion():

    informacion.clear()

    informacion.penup()

    informacion.goto(-150, -175)

    informacion.write(
        f"Vidas: {vidas}   "
        f"Puntos: {puntos}   "
        f"Turnos: {turnos}",
        font=("Arial", 11, "bold")
    )

    informacion.goto(-150, -200)

    informacion.write(
        f"Objetos encontrados: {len(inventario)}",
        font=("Arial", 11, "bold")
    )

    pantalla.update()

def mover_visual(direccion):

    global fila, columna
    global vidas, puntos, turnos
    global inventario
    global partida_terminada

    if partida_terminada:
        return

    nueva_fila, nueva_columna, valido = mover_jugador(
        matriz, fila, columna, direccion
    )

    if not valido:
        return

    fila = nueva_fila

    columna = nueva_columna

    turnos += 1

    vidas, puntos, inventario = procesar_casilla(
        matriz,
        fila,
        columna,
        vidas,
        puntos,
        inventario
    )

    dibujar_laberinto()

    actualizar_informacion()

    if matriz[fila][columna] == ">":

        partida_terminada = True

        mostrar_resultado(
            "¡Felicidades! Encontraste la salida."
        )

    elif vidas <= 0:

        partida_terminada = True

        mostrar_resultado(
            "Te quedaste sin vidas. Has perdido."
        )


def mostrar_resultado(mensaje):

    informacion.goto(-150, -230)

    informacion.write(
        mensaje,
        font=("Arial", 12, "bold")
    )

    informacion.goto(-150, -250)

    informacion.write(
        "R = Jugar otra vez | Q = Salir",
        font=("Arial", 10, "bold")
    )

    pantalla.update()

    print("\n===== FIN DE LA PARTIDA =====")

    print(mensaje)

    print("Puntaje final:", puntos)

    print("Turnos realizados:", turnos)

    print("Objetos encontrados:", len(inventario))

    print("=============================")

    print("\nPresiona R para jugar otra vez.")

    print("Presiona Q para salir.")


def salir_juego():

    global partida_terminada

    partida_terminada = True

    pantalla.bye()

def reiniciar_juego():

    global matriz, fila, columna
    global vidas, puntos, turnos
    global inventario, partida_terminada

    matriz = crear_laberinto()

    fila = 0
    columna = 0

    vidas = vidas_iniciales
    puntos = 0
    turnos = 0

    inventario = []

    partida_terminada = False

    informacion.clear()

    dibujar_laberinto()

    actualizar_informacion()

    print("\n¡Nueva partida iniciada!")

def iniciar_juego_visual(vidas_elegidas):

    global pantalla, dibujante
    global jugador, informacion
    global vidas_iniciales

    global matriz, fila, columna
    global vidas, puntos, turnos
    global inventario, partida_terminada

    vidas_iniciales = vidas_elegidas

    matriz = crear_laberinto()

    fila = 0
    columna = 0

    vidas = vidas_iniciales
    puntos = 0
    turnos = 0

    inventario = []

    partida_terminada = False

    mostrar_reglas()

    print("\nIniciando juego visual...")

    pantalla = turtle.Screen()

    pantalla.setup(450, 520)

    pantalla.title("Laberinto - Proyecto Integrador Majo y Tapia")

    pantalla.bgcolor("black")

    pantalla.tracer(0)

    dibujante = turtle.Turtle()

    dibujante.speed(0)

    dibujante.hideturtle()

    jugador = turtle.Turtle()

    jugador.shape("turtle")

    jugador.color("blue")

    jugador.shapesize(1.2)

    jugador.penup()

    informacion = turtle.Turtle()

    informacion.hideturtle()

    informacion.color("white")

    informacion.penup()

    dibujar_laberinto()

    actualizar_informacion()

    pantalla.listen()

    pantalla.onkey(
        lambda: mover_visual("w"), "w"
    )

    pantalla.onkey(
        lambda: mover_visual("s"), "s"
    )

    pantalla.onkey(
        lambda: mover_visual("a"), "a"
    )

    pantalla.onkey(
        lambda: mover_visual("d"), "d"
    )

    pantalla.onkey(
        lambda: mover_visual("w"), "Up"
    )

    pantalla.onkey(
        lambda: mover_visual("s"), "Down"
    )

    pantalla.onkey(
        lambda: mover_visual("a"), "Left"
    )

    pantalla.onkey(
        lambda: mover_visual("d"), "Right"
    )

    pantalla.onkey(salir_juego, "q")

    pantalla.onkey(reiniciar_juego, "r")

    pantalla.mainloop()

if __name__ == "__main__":

    mostrar_reglas()

    vidas_elegidas = pedir_vidas()

    iniciar_juego_visual(vidas_elegidas)
    
