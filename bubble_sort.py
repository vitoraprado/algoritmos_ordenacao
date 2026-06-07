import time

def bubble_sort(numeros):
    tam = len(numeros)
    flag = True
    tic = time.time()
    while flag:
        flag = False
        for p1 in range(tam - 1):
            if numeros[p1] > numeros[p1 + 1]:
                flag = True
                numeros[p1], numeros[p1+1] = numeros[p1+1],numeros[p1]
    toc = time.time()
    return toc - tic