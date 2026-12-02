# JUEGO: EL LABERINTO PERDIDO - PROYECTO INTEGRADOR
# Integrantes: Tapia Hernandez Jesus Adrian, Maria Jose Sanchez Carrillo
# Fecha: 28/11/2026

import random
import turtle


TAMANO_CASILLA = 50


def crear_laberinto():
    """Crea y devuelve la matriz de 5 x 5 que representa el laberinto."""
    laberinto = [
        [".", ".", "T", ".", "O"],
        ["#", ".", "#", "#", "."],
        ["O", ".", ".", "#", "T"],
        [".", "#", "T", ".", "#"],
        [".", ".", ".", ".", ">"]
    ]
    return laberinto


def crear_estado(vidas_elegidas):
    """Recibe las vidas iniciales y devuelve todos los datos de una partida."""
    return {
        "matriz": crear_laberinto(),
        "fila": 0,
        "columna": 0,
        "vidas_iniciales": vidas_elegidas,
        "vidas": vidas_elegidas,
        "puntos": 0,
        "turnos": 0,
        "inventario": [],
        "partida_terminada": False,
        "salir": False,
        "pantalla": None,
        "dibujante": None,
        "jugador": None,
        "informacion": None
    }


def mostrar_reglas():
    """Muestra las reglas, los controles y el objetivo del juego."""
    print("\n===== EL LABERINTO PERDIDO =====")
    print("Debes encontrar la salida para ganar.")
    print("Pierdes si te quedas sin vidas.")
    print("\nControles:")
    print("W = Arriba")
    print("S = Abajo")
    print("A = Izquierda")
    print("D = Derecha")
    print("También se pueden utilizar las flechas.")
    print("Q = Salir")
    print("R = Reiniciar la partida.")
    print("\nSímbolos:")
    print("Morado = Pared")
    print("Blanco = Camino")
    print("Dorado = Objeto (+10 puntos)")
    print("Rojo = Trampa (-1 vida)")
    print("Verde = Salida")
    print("Tortuga = Jugador")


def mover_jugador(matriz, fila, columna, movimiento):
    """Calcula el movimiento y devuelve la nueva posición y si fue válido."""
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


def procesar_casilla(matriz, fila, columna, vidas, puntos, inventario):
    """Procesa objetos o trampas y devuelve las vidas, puntos e inventario."""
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
    """Solicita y valida la cantidad de vidas iniciales, de 1 a 5."""
    while True:
        entrada = input("\n¿Cuántas vidas deseas tener? (1-5): ").strip()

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


def calcular_resultado(vidas, matriz, fila, columna):
    """Recibe el estado del jugador y devuelve si ganó, perdió o continúa."""
    if matriz[fila][columna] == ">" and vidas > 0:
        return "ganaste"
    elif vidas <= 0:
        return "perdiste"
    elif vidas > 0 and matriz[fila][columna] != ">":
        return "continua"
    else:
        return "continua"


def mostrar_final(estado, mensaje):
    """Recibe el estado y un mensaje e imprime el resumen final."""
    print("\n===== EL LABERINTO PERDIDO - FIN DE LA PARTIDA =====")
    print(mensaje)
    print("Puntaje final:", estado["puntos"])
    print("Turnos realizados:", estado["turnos"])
    print("Objetos encontrados:", len(estado["inventario"]))
    print("=============================")


def dibujar_casilla(dibujante, x, y, color):
    """Dibuja una casilla cuadrada en la posición y con el color indicados."""
    dibujante.penup()
    dibujante.goto(x, y)
    dibujante.setheading(0)
    dibujante.pendown()
    dibujante.color("#3B1750", color)
    dibujante.begin_fill()

    for i in range(4):
        dibujante.forward(TAMANO_CASILLA)
        dibujante.left(90)

    dibujante.end_fill()
    dibujante.penup()


def actualizar_jugador(estado):
    """Actualiza la posición de la tortuga según la matriz."""
    x = -100 + estado["columna"] * TAMANO_CASILLA
    y = 150 - estado["fila"] * TAMANO_CASILLA
    estado["jugador"].penup()
    estado["jugador"].goto(x, y)


def actualizar_informacion(estado):
    """Actualiza en pantalla las vidas, puntos, turnos y objetos."""
    informacion = estado["informacion"]
    informacion.clear()
    informacion.penup()
    informacion.goto(-150, -175)

    informacion.write(
        f"Vidas: {estado['vidas']}   "
        f"Puntos: {estado['puntos']}   "
        f"Turnos: {estado['turnos']}",
        font=("Arial", 11, "bold")
    )

    informacion.goto(-150, -200)
    informacion.write(
        f"Objetos encontrados: {len(estado['inventario'])}",
        font=("Arial", 11, "bold")
    )
    estado["pantalla"].update()


def dibujar_laberinto(estado):
    """Dibuja la matriz completa, el margen y al jugador en Turtle."""
    dibujante = estado["dibujante"]
    dibujante.clear()

    colores = {
        "#": "#3B1750",
        ".": "#FFFFFF",
        "O": "#FFCD45",
        "T": "#FF284C",
        ">": "#43FF62"
    }

    margen = 15
    dibujante.penup()
    dibujante.goto(-125 - margen, -75 - margen)
    dibujante.setheading(0)
    dibujante.color("#3B1750", "#3B1750")
    dibujante.begin_fill()
    dibujante.pendown()

    for i in range(4):
        dibujante.forward(250 + margen * 2)
        dibujante.left(90)

    dibujante.end_fill()
    dibujante.penup()

    for f in range(len(estado["matriz"])):
        for c in range(len(estado["matriz"][f])):
            x = -125 + c * TAMANO_CASILLA
            y = 125 - f * TAMANO_CASILLA
            simbolo = estado["matriz"][f][c]
            color = colores[simbolo]
            dibujar_casilla(dibujante, x, y, color)

    actualizar_jugador(estado)
    estado["pantalla"].update()


def mostrar_resultado_visual(estado, mensaje):
    """Muestra el resultado de la partida en la ventana y en consola."""
    informacion = estado["informacion"]
    informacion.goto(-150, -230)
    informacion.write(mensaje, font=("Arial", 12, "bold"))
    informacion.goto(-150, -250)
    informacion.write(
        "R = Jugar otra vez | Q = Salir",
        font=("Arial", 10, "bold")
    )
    estado["pantalla"].update()
    mostrar_final(estado, mensaje)
    print("\nPresiona R para jugar otra vez.")
    print("Presiona Q para salir.")


def mover_visual(estado, direccion):
    """Procesa un movimiento del teclado y actualiza la partida visual."""
    if estado["partida_terminada"] or estado["salir"]:
        return

    nueva_fila, nueva_columna, valido = mover_jugador(
        estado["matriz"],
        estado["fila"],
        estado["columna"],
        direccion
    )

    if not valido:
        return

    estado["fila"] = nueva_fila
    estado["columna"] = nueva_columna
    estado["turnos"] += 1

    (estado["vidas"], estado["puntos"],
     estado["inventario"]) = procesar_casilla(
        estado["matriz"],
        estado["fila"],
        estado["columna"],
        estado["vidas"],
        estado["puntos"],
        estado["inventario"]
    )

    dibujar_laberinto(estado)
    actualizar_informacion(estado)

    resultado = calcular_resultado(
        estado["vidas"],
        estado["matriz"],
        estado["fila"],
        estado["columna"]
    )

    if resultado == "ganaste":
        estado["partida_terminada"] = True
        mostrar_resultado_visual(
            estado, "¡Felicidades! Encontraste la salida."
        )
    elif resultado == "perdiste":
        estado["partida_terminada"] = True
        mostrar_resultado_visual(
            estado, "Te quedaste sin vidas. Has perdido."
        )


def reiniciar_juego(estado):
    """Reinicia la matriz, las estadísticas y la posición del jugador."""
    estado["matriz"] = crear_laberinto()
    estado["fila"] = 0
    estado["columna"] = 0
    estado["vidas"] = estado["vidas_iniciales"]
    estado["puntos"] = 0
    estado["turnos"] = 0
    estado["inventario"] = []
    estado["partida_terminada"] = False

    estado["informacion"].clear()
    dibujar_laberinto(estado)
    actualizar_informacion(estado)
    print("\nNueva partida iniciada.")


def salir_juego(estado):
    """Marca que se debe cerrar el juego visual."""
    estado["salir"] = True


def iniciar_juego_visual(estado):
    """Configura Turtle y ejecuta el juego visual con un ciclo while."""
    estado["pantalla"] = turtle.Screen()
    estado["pantalla"].setup(450, 520)
    estado["pantalla"].title(
        "El laberinto perdido - Proyecto Final Majo y Tapia"
    )
    estado["pantalla"].bgcolor("#5B5088")
    estado["pantalla"].tracer(0)

    estado["dibujante"] = turtle.Turtle()
    estado["dibujante"].speed(0)
    estado["dibujante"].hideturtle()

    estado["jugador"] = turtle.Turtle()
    estado["jugador"].shape("turtle")
    estado["jugador"].color("#00BFFF")
    estado["jugador"].shapesize(1.2)
    estado["jugador"].penup()

    estado["informacion"] = turtle.Turtle()
    estado["informacion"].hideturtle()
    estado["informacion"].color("white")
    estado["informacion"].penup()

    dibujar_laberinto(estado)
    actualizar_informacion(estado)

    pantalla = estado["pantalla"]
    pantalla.listen()

    pantalla.onkey(lambda: mover_visual(estado, "w"), "w")
    pantalla.onkey(lambda: mover_visual(estado, "s"), "s")
    pantalla.onkey(lambda: mover_visual(estado, "a"), "a")
    pantalla.onkey(lambda: mover_visual(estado, "d"), "d")
    pantalla.onkey(lambda: mover_visual(estado, "w"), "Up")
    pantalla.onkey(lambda: mover_visual(estado, "s"), "Down")
    pantalla.onkey(lambda: mover_visual(estado, "a"), "Left")
    pantalla.onkey(lambda: mover_visual(estado, "d"), "Right")
    pantalla.onkey(lambda: salir_juego(estado), "q")
    pantalla.onkey(lambda: reiniciar_juego(estado), "r")

    print("\nIniciando juego visual...")
    print("Utiliza las teclas W, A, S, D o las flechas.")
    print("Presiona Q para cerrar la ventana.")

    # El while es el ciclo principal.
    while not estado["salir"]:
        try:
            pantalla.update()
        except turtle.Terminator:
            estado["salir"] = True

    try:
        pantalla.bye()
    except turtle.Terminator:
        pass


def main():
    """Organiza el inicio, las partidas, la repetición y el cierre."""
    mostrar_reglas()
    vidas_elegidas = pedir_vidas()

    jugar_otra_vez = True

    while jugar_otra_vez:
        estado = crear_estado(vidas_elegidas)
        iniciar_juego_visual(estado)

        respuesta = input(
            "\n¿Quieres jugar otra vez? (s/n): "
        ).strip().lower()

        while respuesta not in ["s", "n"]:
            print("Opción inexistente. Escribe S o N.")
            respuesta = input(
                "¿Quieres jugar otra vez? (s/n): "
            ).strip().lower()

        if respuesta == "s":
            vidas_elegidas = pedir_vidas()
        else:
            jugar_otra_vez = False

    print("\nGracias por jugar El laberinto perdido.")


if __name__ == "__main__":
    main()