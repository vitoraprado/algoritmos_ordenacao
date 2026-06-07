import time

def shell_sort(numeros):
    tic = time.time()
    tam = len(numeros)
    gap = int(tam/2)
    while gap > 0:
        for i in range(gap,tam):
            temp = numeros[i]
            j = i
            while j >= gap and numeros[j-gap] > temp:
                numeros[j] = numeros[j-gap]
                j = j - gap
            
            numeros[j] = temp
        gap = int(gap/2)
    toc = time.time()
    return toc - tic