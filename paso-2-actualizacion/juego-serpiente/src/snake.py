# -*- coding: utf-8 -*-
# =============================================================
#  JUEGO DE LA SERPIENTE (SNAKE)
#  Materia: Lógica de Programación - UIDE
#  Autor: Luis Jheampier Mosquera Castillo
# =============================================================
#  Cómo se juega:
#    - ESPACIO inicia la partida (y también una partida nueva).
#    - Las flechas o W, A, S, D cambian la dirección de la serpiente.
#    - Comer el alimento (círculo rojo) suma 10 puntos y hace crecer
#      a la serpiente.
#    - Chocar con el borde o con tu propio cuerpo termina la partida.
# =============================================================

import random
import time
import tkinter
import turtle

# ---------- Constantes (valores que no cambian) ----------
TAM = 20                # tamaño de cada casilla, en píxeles
LIMITE = 240            # coordenada máxima permitida (en x y en y)
PAUSA = 0.1             # segundos entre cada movimiento de la serpiente
PUNTOS_POR_COMIDA = 10  # puntos que se ganan al comer

# ---------- Variables del juego (cambian mientras se juega) ----------
cuerpo = []                    # lista de casillas (x, y); la posición 0 es la cabeza
direccion = "derecha"          # dirección en la que se mueve ahora
nueva_direccion = "derecha"    # dirección pedida con el teclado
comida = (0, 0)                # casilla donde está el alimento
puntos = 0                     # puntuación de la partida
estado = "esperando"           # "esperando", "jugando" o "fin"


# =============================================================
#  LÓGICA DEL JUEGO (no dibuja nada, solo decide)
# =============================================================

def crear_comida():
    """Elige una casilla al azar que no esté ocupada por la serpiente."""
    casillas = LIMITE // TAM            # cuántas casillas hay hacia cada lado
    while True:                         # repetimos hasta encontrar una casilla libre
        x = random.randint(-casillas, casillas) * TAM
        y = random.randint(-casillas, casillas) * TAM
        if (x, y) not in cuerpo:        # condicional: ¿la casilla está libre?
            return (x, y)


def iniciar_partida():
    """Deja todo listo para una partida nueva (RF01 y RF12)."""
    global cuerpo, direccion, nueva_direccion, comida, puntos, estado
    cuerpo = [(0, 0), (-TAM, 0), (-2 * TAM, 0)]   # serpiente inicial de 3 casillas
    direccion = "derecha"
    nueva_direccion = "derecha"
    puntos = 0
    comida = crear_comida()
    estado = "jugando"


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


def hay_colision(nueva):
    """Devuelve True si la nueva casilla choca con el borde o con el cuerpo."""
    x, y = nueva
    # Choque con el borde del tablero (RF08)
    if x > LIMITE or x < -LIMITE or y > LIMITE or y < -LIMITE:
        return True
    # Choque con el propio cuerpo (RF09).
    # Se ignora la última casilla (la cola) porque se mueve al avanzar.
    if nueva in cuerpo[:-1]:
        return True
    return False


def avanzar():
    """Un ciclo de movimiento: es lo que se repite durante la partida."""
    global direccion, comida, puntos, estado
    direccion = nueva_direccion          # aplicamos la tecla pulsada (RF02)
    nueva = calcular_nueva_cabeza()

    if hay_colision(nueva):              # ¿choca? entonces termina (RF10)
        estado = "fin"
        return

    cuerpo.insert(0, nueva)              # la cabeza avanza (RF03)
    if nueva == comida:                  # ¿comió? (RF05)
        puntos = puntos + PUNTOS_POR_COMIDA   # suma puntos (RF07)
        comida = crear_comida()               # nuevo alimento (RF04)
        # no quitamos la cola: la serpiente crece (RF06)
    else:
        cuerpo.pop()                     # si no comió, la cola avanza


# =============================================================
#  TECLADO
#  No se permite dar la vuelta de golpe (ir a la izquierda mientras
#  se va a la derecha), porque la serpiente chocaría con su cuerpo.
# =============================================================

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


def pulsar_espacio():
    """ESPACIO inicia la partida si todavía no se está jugando."""
    if estado != "jugando":
        iniciar_partida()


# =============================================================
#  DIBUJO (usa la librería turtle)
# =============================================================

def preparar_ventana():
    """Crea la ventana, el borde del tablero y los 'lápices' para dibujar."""
    global ventana, lapiz, pluma_comida, marcador, mensaje

    ventana = turtle.Screen()
    ventana.title("Juego de la serpiente")
    ventana.bgcolor("black")
    ventana.setup(width=560, height=620)
    ventana.tracer(0)        # apagamos la animación automática; dibujamos nosotros

    # Borde del tablero: un cuadrado dibujado con un bucle for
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

    # Lápiz que estampa los cuadrados de la serpiente
    lapiz = turtle.Turtle()
    lapiz.shape("square")
    lapiz.shapesize(0.9, 0.9)
    lapiz.speed(0)
    lapiz.penup()

    # Alimento
    pluma_comida = turtle.Turtle()
    pluma_comida.shape("circle")
    pluma_comida.shapesize(0.8, 0.8)
    pluma_comida.color("red")
    pluma_comida.speed(0)
    pluma_comida.penup()
    pluma_comida.hideturtle()

    # Marcador de puntos (arriba)
    marcador = turtle.Turtle()
    marcador.hideturtle()
    marcador.speed(0)
    marcador.color("white")
    marcador.penup()
    marcador.goto(0, LIMITE + TAM + 10)

    # Mensajes grandes (inicio y fin de la partida)
    mensaje = turtle.Turtle()
    mensaje.hideturtle()
    mensaje.speed(0)
    mensaje.color("yellow")
    mensaje.penup()
    mensaje.goto(0, -60)

    # Teclado: asociamos cada tecla con su función
    ventana.listen()
    ventana.onkeypress(ir_arriba, "Up")
    ventana.onkeypress(ir_abajo, "Down")
    ventana.onkeypress(ir_izquierda, "Left")
    ventana.onkeypress(ir_derecha, "Right")
    ventana.onkeypress(ir_arriba, "w")
    ventana.onkeypress(ir_abajo, "s")
    ventana.onkeypress(ir_izquierda, "a")
    ventana.onkeypress(ir_derecha, "d")
    ventana.onkeypress(pulsar_espacio, "space")


def dibujar():
    """Dibuja en pantalla el estado actual del juego."""
    # Serpiente: borramos los cuadrados anteriores y estampamos los nuevos
    lapiz.clearstamps()
    for i in range(len(cuerpo)):         # recorremos todas las casillas
        if i == 0:
            lapiz.color("#32CD32")       # la cabeza va en verde claro
        else:
            lapiz.color("#006400")       # el cuerpo va en verde oscuro
        lapiz.goto(cuerpo[i])
        lapiz.stamp()
    lapiz.goto(1000, 1000)               # alejamos el lápiz para que no estorbe

    # Alimento
    if estado == "esperando":
        pluma_comida.hideturtle()
    else:
        pluma_comida.goto(comida)
        pluma_comida.showturtle()

    # Puntuación (RF07)
    marcador.clear()
    marcador.write("Puntos: " + str(puntos), align="center",
                   font=("Arial", 16, "bold"))

    # Mensajes de inicio y de fin (RF11)
    mensaje.clear()
    if estado == "esperando":
        mensaje.write("JUEGO DE LA SERPIENTE\nPresiona ESPACIO para iniciar\n"
                      "Flechas o W A S D para moverte",
                      align="center", font=("Arial", 16, "bold"))
    elif estado == "fin":
        mensaje.write("FIN DE LA PARTIDA\nPuntuación final: " + str(puntos) +
                      "\nPresiona ESPACIO para jugar de nuevo",
                      align="center", font=("Arial", 16, "bold"))


# =============================================================
#  PROGRAMA PRINCIPAL
# =============================================================

def main():
    preparar_ventana()
    try:
        while True:                      # bucle principal del juego
            if estado == "jugando":
                avanzar()
            dibujar()
            ventana.update()
            time.sleep(PAUSA)
    except turtle.Terminator:            # el jugador cerró la ventana
        print("Ventana cerrada. ¡Hasta luego!")
    except tkinter.TclError:
        print("Ventana cerrada. ¡Hasta luego!")


if __name__ == "__main__":
    main()
