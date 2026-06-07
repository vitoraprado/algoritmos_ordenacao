import time

def selection_sort(numeros):
    tam = len(numeros)
    tic = time.time()
    for p1 in range(tam):
        menor = numeros[p1]
        emenor = p1
        for p2 in range(p1 + 1, tam):
            if numeros[p2] < menor:
                menor = numeros[p2]
                emenor = p2
        numeros[p1], numeros[emenor] = numeros[emenor], numeros[p1]
    toc = time.time()
    return toc - tic