import time

def heapify(numeros, n, i):
    maior = i
    esq = 2 * i + 1
    dir = 2 * i + 2
    
    if esq < n and numeros[esq] > numeros[maior]:
        maior = esq
        
    if dir < n and numeros[dir] > numeros[maior]:
        maior = dir
        
    if maior != i:
        numeros[i], numeros[maior] = numeros[maior], numeros[i]
        heapify(numeros, n, maior)


def heap_sort(numeros):
    tic = time.time()
    n = len(numeros)
    
    for i in range((n // 2) - 1, -1, -1):
        heapify(numeros, n, i)
        
    for i in range(n - 1, 0, -1):
        numeros[0], numeros[i] = numeros[i], numeros[0]
        
        heapify(numeros, i, 0)
        
    toc = time.time()
    return toc - tic