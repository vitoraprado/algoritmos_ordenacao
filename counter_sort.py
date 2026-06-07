import time

def counter_sort(numeros) :
    tic = time.time()

    n = len(numeros)

    maior = max(numeros)
    
    contador = [0] * (maior+1)

    for valor in numeros:
        contador[valor] += 1

    for i in range(1, maior + 1):
        contador[i] += contador[i-1]

    resultado = [0] * n
    for i in range(n-1, -1, -1):
        v = numeros[i]
        resultado[contador[v] - 1] = v
        contador[v] -= 1

    toc = time.time()
    return toc - tic