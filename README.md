# Juego de la serpiente (Snake)

Proyecto de la materia **Lógica de Programación** — Universidad Internacional del Ecuador (UIDE).
Autor: Luis Jheampier Mosquera Castillo

## Estado del proyecto

- [x] **Paso 1:** repositorio, diagramas de flujo, entorno y avance inicial del código
- [ ] **Paso 2:** funcionalidades completas, condicionales, bucles y comentarios

## Descripción

Versión del clásico juego de la serpiente: el jugador controla una serpiente que se mueve por un tablero,
come alimentos, crece y suma puntos. La partida termina si choca con el borde o con su propio cuerpo.

## Funcionalidades previstas

| Código | Funcionalidad |
| --- | --- |
| RF01 | Iniciar una partida |
| RF02 | Controlar la dirección con el teclado |
| RF03 | Mover la serpiente de forma continua |
| RF04 | Generar alimentos en el tablero |
| RF05 | Detectar cuándo la serpiente come |
| RF06 | Aumentar la longitud al comer |
| RF07 | Actualizar la puntuación |
| RF08 | Detectar choque con el borde |
| RF09 | Detectar choque con el propio cuerpo |
| RF10 | Finalizar la partida al chocar |
| RF11 | Mostrar la puntuación final |
| RF12 | Iniciar una nueva partida |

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

Diagramas elaborados a partir de las funcionalidades identificadas.

![Diagrama de flujo de una partida](docs/diagramas/flujo_partida.png)

![Diagrama de flujo de un ciclo de movimiento](docs/diagramas/flujo_movimiento.png)

## Avance inicial (Paso 1)

El código actual crea la ventana, dibuja el borde del tablero y mueve la serpiente (una sola casilla)
con las flechas del teclado. Al tocar el borde vuelve al centro, solo para comprobar el movimiento.
Todavía no hay alimento, crecimiento, puntuación ni fin de partida.
