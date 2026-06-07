import time

def insertion_sort(numeros):
    tam = len(numeros)
    tic = time.time()
    for p1 in range(1, tam):
        bk = numeros[p1]
        p2 = p1 - 1
        while p2 >= 0 and numeros[p2] > bk:
            numeros[p2 + 1] = numeros[p2]
            p2 -= 1
        numeros[p2 + 1] = bk
    toc = time.time()
    return toc - tic