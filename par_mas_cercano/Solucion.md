# Par de puntos más cercanos

## 1. Complejidad de rec

Cada llamada sobre más de tres puntos resuelve dos mitades. Después fusiona las listas ordenadas por Y y forma una franja con los puntos que están a menos de delta del corte. Ambos recorridos cuestan Θ(n).

¿Por qué el doble ciclo de la franja también cuesta O(n)? Sea delta la menor distancia obtenida de las dos mitades antes de revisar la franja. Para un punto solo interesan los siguientes con diferencia en Y menor que delta. En esa ventana hay un rectángulo de ancho delta y alto delta por cada mitad. Si dividimos cada rectángulo en cuatro cuadrados de lado delta/2, dos puntos de la misma mitad en un cuadrado quedarían a menos de delta. Por eso caben a lo sumo ocho puntos contando el actual, y basta comparar hasta siete sucesores. Si delta ya vale cero, la distancia es óptima y la franja queda vacía.

La recurrencia es T(n) = T(⌊n/2⌋) + T(⌈n/2⌉) + Θ(n), con T(n) = Θ(1) para n ≤ 3. En el Teorema Maestro, a = 2, b = 2 y n^(log₂ 2) = n. El trabajo de combinación es del mismo orden (caso 2), así que **rec tarda Θ(n log n)**. El arreglo auxiliar ocupa Θ(n) y la pila O(log n).

## 2. Componentes de divide y vencerás

| Componente en el código C | Qué hace |
|---|---|
| Caso base, n ≤ 3 | Prueba todos los pares del tramo y deja sus puntos ordenados por Y. |
| Dividir, med y x_corte | Separa por índice los puntos previamente ordenados por X. Guarda la coordenada del corte antes de cambiar el orden. |
| Vencer, dL y dR | Resuelve cada mitad y toma delta como la menor de sus dos distancias. |
| Combinar, aux y la franja | Fusiona por Y y revisa los pares que podrían mejorar delta al cruzar el corte. Devuelve la menor distancia encontrada. |

## Preguntas anotadas en el programa

- **Costo de qsort.** En el análisis habitual se supone un ordenamiento por X de O(n log n). El estándar de C deja el algoritmo y su cota a la implementación. Un quicksort con particiones desfavorables puede tardar Θ(n²).
- **Costo total de par_mas_cercano.** Es el costo del ordenamiento inicial más Θ(n log n) de rec. Con un ordenamiento de peor caso O(n log n), el total queda en Θ(n log n).
- **Salida esperada.** El par (2, 3) y (3, 4) tiene distancia √((3−2)² + (4−3)²) = √2. Con cuatro decimales se imprime `Distancia minima: 1.4142`.

Desde esta carpeta ejecuta `python solucion.py` para reproducir el ejemplo.
