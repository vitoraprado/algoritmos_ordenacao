import time

def merge_sort(numeros):
    tic = time.time()
    merge(numeros)
    toc = time.time()
    return toc - tic

def merge(numeros):
    if len(numeros) > 1:
        meio = len(numeros) // 2
        esquerda = numeros[:meio]
        direita = numeros[meio:]

        merge(esquerda)
        merge(direita)

        i = j = k = 0

        while i < len(esquerda) and j < len(direita):
            if esquerda[i] < direita[j]:
                numeros[k] = esquerda[i]
                i += 1
            else:
                numeros[k] = direita[j]
                j += 1
            k += 1
        
        while i < len(esquerda):
            numeros[k] = esquerda[i]
            i += 1
            k += 1

        while j < len(direita):
            numeros[k] = direita[j]
            j += 1
            k += 1