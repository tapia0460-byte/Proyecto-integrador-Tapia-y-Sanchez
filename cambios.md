# Proyecto-integrador-Tapia-y-Sanchez
Proyecto integrador programación 1

v1.0 - 28/nov - Primera versión del laberinto/mazmorra generada aleatoriamente

v2.0 - 29/nov - Nuevo código para el mapa, ahora es predeterminado. Nuevos símbolos para representar al jugador, paredes y la salida. Hay mensajes y opciones para iniciar la partida, ver las reglas o salir. Más símbolos por añadir.

v2.0.1 - 30/nov - Nuevos símbolos para trampas, intento de ejecutar laberinto en visual.

dibujante.hideturtle()
    dibujante.penup()

    colores = {
        "#": "#30343B",
        ".": "#F1F1F1",
        "E": "#36A269",
        "x": "#D95B5B"
    }

    filas = len(matriz)
    columnas = len(matriz[0])

    inicio_x = -(columnas * tamano) / 2
    inicio_y = (filas * tamano) / 2

    for fila in range(filas):
        for columna in range(columnas):

            x = inicio_x + columna * tamano
            y = inicio_y - fila * tamano

            # Determinar el color de la casilla
            if fila == fila_jugador and columna == columna_jugador:
                color = "#E5B83D"
            else:
                color = colores[matriz[fila][columna]]

            # Dibujar el cuadrado
            dibujante.goto(x, y)
            dibujante.color("black", color)
            dibujante.pendown()
            dibujante.begin_fill()

            for lado in range(4):
                dibujante.forward(tamano)
                dibujante.right(90)

            dibujante.end_fill()
            dibujante.penup()

    ventana.update()
