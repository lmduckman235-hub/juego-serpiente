# Juego de la serpiente (Snake)

Proyecto de la materia **Lógica de Programación** — Universidad Internacional del Ecuador (UIDE).
Autor: Luis Jheampier Mosquera Castillo

## Estado del proyecto

- [x] **Paso 1:** repositorio, diagramas de flujo, entorno y avance inicial del código
- [x] **Paso 2:** funcionalidades completas, condicionales, bucles y comentarios

## Descripción

Versión del clásico juego de la serpiente: el jugador controla una serpiente que se mueve por un tablero,
come alimentos, crece y suma puntos. La partida termina si choca con el borde o con su propio cuerpo.

## Cómo se juega

| Tecla | Acción |
| --- | --- |
| ESPACIO | Iniciar la partida (y empezar una nueva al terminar) |
| Flechas o W, A, S, D | Cambiar la dirección de la serpiente |

- Comer un alimento (círculo rojo) suma 10 puntos y hace crecer a la serpiente.
- Chocar con el borde del tablero o con tu propio cuerpo termina la partida.
- No se puede dar la vuelta de golpe (por ejemplo, ir a la izquierda mientras se va a la derecha).

## Entorno de desarrollo

- Lenguaje: Python 3
- Librería gráfica: `turtle` (viene incluida con Python)
- Editor: [escribe aquí tu editor, por ejemplo Visual Studio Code]
- Control de versiones: Git y GitHub

## Cómo ejecutarlo

```
python src/snake.py
```

En Linux, si aparece un error por `tkinter`, instálalo con `sudo apt install python3-tk`.

## Relación entre las funcionalidades y el código

| Código | Funcionalidad | Dónde está en `src/snake.py` |
| --- | --- | --- |
| RF01 | Iniciar una partida | `pulsar_espacio()` e `iniciar_partida()` |
| RF02 | Controlar la dirección | `ir_arriba()`, `ir_abajo()`, `ir_izquierda()`, `ir_derecha()` |
| RF03 | Movimiento continuo | bucle principal en `main()` y `avanzar()` |
| RF04 | Generar alimentos | `crear_comida()` |
| RF05 | Detectar que comió | condicional `if nueva == comida` en `avanzar()` |
| RF06 | Aumentar la longitud | `avanzar()`: si comió, no se quita la cola |
| RF07 | Actualizar la puntuación | variable `puntos` en `avanzar()` |
| RF08 | Choque con el borde | `hay_colision()` |
| RF09 | Choque con el cuerpo | `hay_colision()` |
| RF10 | Finalizar la partida | `avanzar()`: `estado = "fin"` |
| RF11 | Mostrar la puntuación final | mensaje de fin en `dibujar()` |
| RF12 | Nueva partida | `pulsar_espacio()` e `iniciar_partida()` |

## Cómo está organizado el código

- **Lógica del juego:** funciones que deciden qué pasa, sin dibujar (`crear_comida`, `calcular_nueva_cabeza`, `hay_colision`, `avanzar`).
- **Teclado:** funciones que cambian la dirección o inician la partida.
- **Dibujo:** `preparar_ventana()` y `dibujar()`, que usan la librería `turtle`.
- **Programa principal:** `main()` contiene el bucle que repite el juego hasta cerrar la ventana.

La serpiente se guarda como una lista de casillas `(x, y)`; la posición 0 es la cabeza. En cada ciclo se agrega
una nueva cabeza y, si no comió, se quita la cola.

## Estructura del repositorio

```
juego-serpiente/
├── README.md
├── .gitignore
├── docs/
│   └── diagramas/
│       ├── flujo_partida.png
│       └── flujo_movimiento.png
└── src/
    └── snake.py
```

## Diagramas de flujo

![Diagramas de flujos .raptor] https://drive.google.com/drive/project/1-dJL_HMj1L7X5Y9-C0L-yFtFBAgDdBY0?usp=drive_link

## Limitaciones

El juego no incluye menú principal, pausa, registro de récord ni aumento de la velocidad; la velocidad es constante.
