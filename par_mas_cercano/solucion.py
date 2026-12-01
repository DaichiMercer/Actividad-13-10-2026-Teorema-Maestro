from math import dist, inf


def rec(puntos, inicio, fin, auxiliar):
    if fin - inicio <= 3:
        minimo = inf
        for D in range(inicio, fin):
            for DM in range(D + 1, fin):
                minimo = min(minimo, dist(puntos[D], puntos[DM]))
        puntos[inicio:fin] = sorted(puntos[inicio:fin], key=lambda punto: punto[1])
        return minimo

    medio = (inicio + fin) // 2
    corte = puntos[medio][0]
    izquierda = rec(puntos, inicio, medio, auxiliar)
    derecha = rec(puntos, medio, fin, auxiliar)
    minimo = min(izquierda, derecha)

    izq, der = inicio, medio
    for D in range(inicio, fin):
        if der == fin or (izq < medio and puntos[izq][1] <= puntos[der][1]):
            auxiliar[D] = puntos[izq]
            izq += 1
        else:
            auxiliar[D] = puntos[der]
            der += 1

    franja = []
    for D in range(inicio, fin):
        puntos[D] = auxiliar[D]
        if abs(puntos[D][0] - corte) < minimo:
            franja.append(puntos[D])

    for D in range(len(franja)):
        DM = D + 1
        while DM < len(franja) and franja[DM][1] - franja[D][1] < minimo:
            minimo = min(minimo, dist(franja[D], franja[DM]))
            DM += 1
    return minimo


def par_mas_cercano(puntos):
    ordenados = sorted(puntos)
    return rec(ordenados, 0, len(ordenados), [None] * len(ordenados))


if __name__ == "__main__":
    puntos = [(2, 3), (12, 30), (40, 50), (5, 1), (12, 10), (3, 4)]
    print(f"Distancia minima: {par_mas_cercano(puntos):.4f}")
