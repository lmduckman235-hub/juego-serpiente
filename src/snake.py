# -*- coding: utf-8 -*-
# =============================================================
#  JUEGO DE LA SERPIENTE (SNAKE) - AVANCE INICIAL (Paso 1)
#  Materia: Lógica de Programación - UIDE
#  Autor: Luis Jeamphier Mosquera Castillo
# =============================================================
#  En este avance: se crea la ventana, se dibuja el borde del tablero
#  y la serpiente (por ahora una sola casilla) se mueve sola y cambia
#  de dirección con las flechas del teclado.
#  Todavía NO hay alimento, crecimiento, puntuación ni fin de partida;
#  eso se hace en el Paso 2.
# =============================================================

import time
import tkinter
import turtle

# ---------- Constantes ----------
TAM = 20        # tamaño de cada casilla, en píxeles
LIMITE = 240    # coordenada máxima permitida (en x y en y)
PAUSA = 0.01     # segundos entre cada movimiento

# ---------- Variables del juego ----------
cuerpo = [(0, 0)]              # por ahora, solo la cabeza
direccion = "derecha"          # dirección en la que se mueve ahora
nueva_direccion = "derecha"    # dirección pedida con el teclado
choques = 0                    # cuántas veces tocó el borde (solo para probar)


def calcular_nueva_cabeza():
    """Calcula en qué casilla estará la cabeza después de avanzar."""
    x, y = cuerpo[0]
    if direccion == "arriba":
        y = y + TAM
    elif direccion == "abajo":
        y = y - TAM
    elif direccion == "izquierda":
        x = x - TAM
    elif direccion == "derecha":
        x = x + TAM
    return (x, y)


def hay_colision_borde(nueva):
    """Devuelve True si la nueva casilla está fuera del tablero."""
    x, y = nueva
    if x > LIMITE or x < -LIMITE or y > LIMITE or y < -LIMITE:
        return True
    return False


def avanzar():
    """Un ciclo de movimiento."""
    global direccion, cuerpo, nueva_direccion, choques
    direccion = nueva_direccion
    nueva = calcular_nueva_cabeza()
    if hay_colision_borde(nueva):
        # Por ahora, al tocar el borde volvemos al centro (solo para probar)
        choques = choques + 1
        cuerpo = [(0, 0)]
        direccion = "derecha"
        nueva_direccion = "derecha"
    else:
        cuerpo[0] = nueva


# ---------- Teclado ----------
def ir_arriba():
    global nueva_direccion
    if direccion != "abajo":
        nueva_direccion = "arriba"


def ir_abajo():
    global nueva_direccion
    if direccion != "arriba":
        nueva_direccion = "abajo"


def ir_izquierda():
    global nueva_direccion
    if direccion != "derecha":
        nueva_direccion = "izquierda"


def ir_derecha():
    global nueva_direccion
    if direccion != "izquierda":
        nueva_direccion = "derecha"


# ---------- Dibujo ----------
def preparar_ventana():
    global ventana, lapiz, marcador

    ventana = turtle.Screen()
    ventana.title("Juego de la serpiente - Avance inicial")
    ventana.bgcolor("black")
    ventana.setup(width=560, height=620)
    ventana.tracer(0)

    # Borde del tablero (un cuadrado dibujado con un bucle for)
    borde = turtle.Turtle()
    borde.hideturtle()
    borde.speed(0)
    borde.color("white")
    borde.pensize(3)
    borde.penup()
    borde.goto(-LIMITE - TAM // 2, -LIMITE - TAM // 2)
    borde.pendown()
    for lado in range(4):
        borde.forward(2 * LIMITE + TAM)
        borde.left(90)

    # Lápiz que estampa la serpiente
    lapiz = turtle.Turtle()
    lapiz.shape("square")
    lapiz.shapesize(0.9, 0.9)
    lapiz.color("#32CD32")
    lapiz.speed(0)
    lapiz.penup()

    # Texto de prueba arriba
    marcador = turtle.Turtle()
    marcador.hideturtle()
    marcador.speed(0)
    marcador.color("white")
    marcador.penup()
    marcador.goto(0, LIMITE + TAM + 10)

    ventana.listen()
    ventana.onkeypress(ir_arriba, "Up")
    ventana.onkeypress(ir_abajo, "Down")
    ventana.onkeypress(ir_izquierda, "Left")
    ventana.onkeypress(ir_derecha, "Right")


def dibujar():
    lapiz.clearstamps()
    for casilla in cuerpo:
        lapiz.goto(casilla)
        lapiz.stamp()
    lapiz.goto(1000, 1000)
    marcador.clear()
    marcador.write("Toques al borde: " + str(choques), align="center",
                   font=("Arial", 14, "bold"))


def main():
    preparar_ventana()
    try:
        while True:                 # bucle principal
            avanzar()
            dibujar()
            ventana.update()
            time.sleep(PAUSA)
    except turtle.Terminator:
        print("Ventana cerrada.")
    except tkinter.TclError:
        print("Ventana cerrada.")


if __name__ == "__main__":
    main()
