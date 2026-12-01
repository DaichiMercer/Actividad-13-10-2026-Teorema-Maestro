def buscar(arbol, indice, objetivo):
    if indice >= len(arbol):
        return -1
    if arbol[indice] == objetivo:
        return indice
    izquierda = buscar(arbol, 2 * indice + 1, objetivo)
    if izquierda != -1:
        return izquierda
    return buscar(arbol, 2 * indice + 2, objetivo)


if __name__ == "__main__":
    arbol = [50, 30, 70, 10, 40, 60, 20]
    for D in (60, 40, 99):
        posicion = buscar(arbol, 0, D)
        if posicion == -1:
            print(f"Valor {D} no esta en el arbol")
        else:
            print(f"Valor {D} encontrado en el indice {posicion}")
 
