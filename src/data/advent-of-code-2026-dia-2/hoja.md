# Advent of Code 2026 — Día 2: Fulminating Farmland

Segundo día del calendario: un robot que riega, fertiliza y deshierba siguiendo waypoints de colores. El problema no pide simular el recorrido completo, pide **una sola cifra**: la distancia total que recorre el robot al ejecutar un programa de instrucciones.

## El escenario

Los waypoints están sembrados en un patrón de seis colores que se repite sin fin:

```
roygbvroygbvroygbvroygbvroygbvroygbv...
```

Cada letra es un color —rojo (`r`), naranja (`o`), amarillo (`y`), verde (`g`), azul (`b`) y violeta (`v`)— y el robot arranca parado en un waypoint rojo.

El programa es una cadena como `obbvb`. Cada instrucción dice *a qué color ir*, no cuánto caminar: el robot siempre se desplaza al **siguiente** waypoint de ese color y se detiene ahí. La siguiente instrucción se mide desde esa nueva posición, no desde el origen.

Hay un detalle que define todo el problema: si el robot ya está parado sobre el color que le piden, no se queda quieto — camina los seis pasos de la vuelta completa hasta el *siguiente* waypoint de ese mismo color.

## La regla

Numerando los colores de 0 a 5 en el orden del patrón (`r`=0, `o`=1, `y`=2, `g`=3, `b`=4, `v`=5), la posición del robot solo importa **módulo 6**. Para una instrucción con índice `ti` desde una posición `pos`:

```
paso = (ti - pos) % 6
si paso == 0: paso = 6      # el siguiente, no el actual
total += paso
pos = (pos + paso) % 6
```

Eso es todo el algoritmo: cuentas acumuladas, sin arreglos de waypoints ni memoria del recorrido. La distancia total crece con la longitud del programa, así que la otra decisión de diseño es no construir nunca el camino — solo sumar pasos.

## La traza del ejemplo

Con `obbvb` el robot hace cinco movimientos y termina en 16:

```
posición 0  (rojo)   instrucción o (1)   paso (1-0)%6 = 1
posición 1  (naranja) instrucción b (4)  paso (4-1)%6 = 3
posición 4  (azul)    instrucción b (4)  paso (4-4)%6 = 0 → 6
posición 4  (azul)    instrucción v (5)  paso (5-4)%6 = 1
posición 5  (violeta) instrucción b (4)  paso (4-5)%6 = 5
                                          total = 1+3+6+1+5 = 16
```

El tercer movimiento es el que se lleva la atención: pedir azul estando en azul cuesta 6, no 0. Y el último muestra el otro caso incómodo: pedir azul desde violeta también cuesta 5, porque la vuelta se cierra por delante, no por detrás.

## El código

```python
#!/usr/bin/env python3
"""Advent of Code 2026 - Dia 2 ("Fulminating Farmland")."""
import sys

COLORES = "roygbv"
INDICE = {c: i for i, c in enumerate(COLORES)}


def distancia(programa: str) -> int:
    pos = 0  # 0 = rojo
    total = 0
    for color in programa.strip():
        if color not in INDICE:
            continue  # ignora saltos de linea y espacios
        ti = INDICE[color]
        paso = (ti - pos) % 6
        if paso == 0:
            paso = 6  # "el siguiente" waypoint de ese color, no el actual
        total += paso
        pos = (pos + paso) % 6
    return total


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("uso: python3 aoc2026_dia2.py <programa|archivo>")
    arg = sys.argv[1]
    if arg.endswith(".txt"):
        with open(arg, encoding="utf-8") as fh:
            programa = fh.read()
    else:
        programa = arg
    print(distancia(programa))


if __name__ == "__main__":
    main()
```

## Cómo correrlo

```bash
python3 aoc2026_dia2.py obbvb     # 16
python3 aoc2026_dia2.py roygbv    # 11
python3 aoc2026_dia2.py vbgyor    # 30
python3 aoc2026_dia2.py vvvvvv    # 35
python3 aoc2026_dia2.py input.txt # el programa real
```

Acepta el programa pegado en la línea de comandos o un archivo (basta que termine en `.txt`). Los cuatro ejemplos del enunciado se reproducen exactos.

## Lo que queda

La respuesta real depende del programa completo, que es el input personal de la cuenta de Advent of Code: vive detrás de la sesión, así que hay que pegar el texto o dejar el archivo junto al script. La parte 2 del día solo se revela al resolver la parte 1 con ese input.
