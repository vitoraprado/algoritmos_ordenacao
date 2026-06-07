import time

def quick_sort(numeros,low,high):
    tic = time.time()
    quick(numeros, low, high)
    toc = time.time()
    return toc - tic

def mediana(numeros, low, high):
    mid = (low + high) // 2

    if numeros[low] > numeros[mid]:
        numeros[low], numeros[mid] = numeros[mid], numeros[low]
    if numeros[low] > numeros[high]:
        numeros[low], numeros[high] = numeros[high], numeros[low]
    if numeros[mid] > numeros[high]:
        numeros[mid], numeros[high] = numeros[high], numeros[mid]
    
    numeros[mid], numeros[high] = numeros[high], numeros[mid]
    return numeros[high]

def particionar(numeros, low, high):
    pivo = mediana(numeros, low, high)
    
    i = low - 1
    for j in range(low, high):
        if numeros[j] <= pivo:
            i += 1
            numeros[i], numeros[j] = numeros[j], numeros[i]
            
    numeros[i + 1], numeros[high] = numeros[high], numeros[i + 1]
    return i + 1

def quick(numeros, low, high):
    if low < high:
        pi = particionar(numeros, low, high)
        quick(numeros, low, pi - 1)
        quick(numeros, pi + 1, high)