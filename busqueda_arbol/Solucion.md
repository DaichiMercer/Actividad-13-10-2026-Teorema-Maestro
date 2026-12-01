# Búsqueda en un árbol binario completo

## 1. Complejidad de buscar

**Peor caso: Θ(n).** Si el objetivo falta, cada uno de los n nodos requiere una comparación. También se realizan llamadas a hijos vacios, con costo constante por llamada. Si aparece en la raíz, la función termina inmediatamente y el mejor caso es Θ(1). La pila ocupa O(log n) porque el árbol es completo y las llamadas siguen una rama a la vez.

Para un árbol perfecto con n = 2ʰ − 1 nodos, ambos hijos tienen (n−1)/2 nodos. La recurrencia de peor caso es T(n) = 2T((n−1)/2) + Θ(1). Midiendo el tamaño por n+1 se obtiene la forma del Teorema Maestro con a = 2, b = 2 y f(n) constante. Aplica el caso 1 y el resultado es lineal. En un árbol completo con el último nivel parcialmente lleno, los hijos pueden tener tamaños distintos. El conteo de una visita por nodo sigue dando Θ(n).

## 2. Cómo reducir la complejidad

Para una consulta aislada en este arreglo, cualquier nodo pendiente podría contener el objetivo. Si se harán muchas consultas, se puede construir en Θ(n) esperado un diccionario de valor a índice y luego consultar en O(1) esperado, usando O(n) de memoria adicional. Para conservar el índice que regresaría buscar cuando un valor se repite, se recorre en orden raíz, izquierda y derecha y se guarda solo la primera aparición. Si cambia el árbol, se actualiza el índice.

Otra opción es almacenar los valores en un árbol binario de búsqueda balanceado, que permite descartar una rama en cada comparación y buscar en O(log n). Construirlo mediante inserciones cuesta O(n log n). Para devolver las posiciones originales se guarda también el índice de cada valor.

## 3. Componentes de divide y vencerás en buscar

| Componente | Dónde aparece y qué hace |
|---|---|
| Casos base | Si i ≥ n devuelve −1. Si arbol[i] coincide devuelve i. |
| Dividir | Los hijos en 2i+1 y 2i+2 identifican los dos subárboles sin copiar el arreglo. |
| Vencer | Llama primero a buscar en el hijo izquierdo. Solo explora el derecho si el objetivo sigue pendiente. |
| Combinar | Devuelve el índice izquierdo si hubo coincidencia. En otro caso devuelve el resultado derecho, que puede valer −1. Cuesta Θ(1). |

## Prueba del adjunto

Con el arreglo [50, 30, 70, 10, 40, 60, 20], los índices se visitan en orden 0, 1, 3, 4, 2, 5, 6 hasta encontrar el objetivo.

| Objetivo | Resultado | Nodos comparados |
|---|---|---:|
| 60 | Índice 5 | 6 |
| 40 | Índice 4 | 4 |
| 99 | Ausente (−1) | 7 |

Desde esta carpeta ejecuta `python solucion.py` para reproducir las tres búsquedas.
