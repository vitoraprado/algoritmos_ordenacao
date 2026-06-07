# Vítor Almeida Prado - 5165441
# Parar o programa -> Ctrl + C [terminal]

#Para comparar melhor os algoritmos mais complexos (Shell -> ...), comente os outros códigos (Bubble, Insertion, Selection)

import random
import copy
import matplotlib.pyplot as plt

import bubble_sort as bubble
import selection_sort as selection
import insertion_sort as insertion
import shell_sort as shell
import merge_sort as merge
import quick_sort as quick
import heap_sort as heap
import counter_sort as counter
import tim_sort as tim
import radix_sort as radix
import bucket_sort as bucket

# Main
plt.ion()
fig, ax = plt.subplots()

tamanhos = []
tempos_bubble = []
tempos_select = []
tempos_insertion = []
tempos_shell = []
tempos_merge = []
tempos_quick = []
tempos_heap = []
tempos_counter = []
tempos_tim = []
tempos_radix = []
tempos_bucket = []

tamanho = 1000

while True:
    vetor = [random.randint(0, 10000) for _ in range(tamanho)]

    #tempos_bubble.append(bubble.bubble_sort(copy.deepcopy(vetor)))
    #tempos_select.append(selection.selection_sort(copy.deepcopy(vetor)))
    #tempos_insertion.append(insertion.insertion_sort(copy.deepcopy(vetor)))
    tempos_shell.append(shell.shell_sort(copy.deepcopy(vetor)))
    tempos_merge.append(merge.merge_sort(copy.deepcopy(vetor)))
    tempos_quick.append(quick.quick_sort(copy.deepcopy(vetor), 0, tamanho-1))
    tempos_heap.append(heap.heap_sort(copy.deepcopy(vetor)))
    tempos_counter.append(counter.counter_sort(copy.deepcopy(vetor)))
    tempos_tim.append(tim.tim_sort(copy.deepcopy(vetor)))
    tempos_radix.append(radix.radix_sort(copy.deepcopy(vetor)))
    tempos_bucket.append(bucket.bucket_sort(copy.deepcopy(vetor)))
    tamanhos.append(tamanho)

    ax.clear()
    #ax.plot(tamanhos, tempos_bubble, label="Bubble Sort")
    #ax.plot(tamanhos, tempos_select, label="Selection Sort")
    #ax.plot(tamanhos, tempos_insertion, label="Insertion Sort")
    ax.plot(tamanhos, tempos_shell, label="Shell Sort")
    ax.plot(tamanhos, tempos_merge, label="Merge Sort")
    ax.plot(tamanhos, tempos_quick, label="Quick Sort")
    ax.plot(tamanhos, tempos_heap, label="Heap Sort")
    ax.plot(tamanhos, tempos_counter, label="Counter Sort")
    ax.plot(tamanhos, tempos_tim, label="Tim Sort")
    ax.plot(tamanhos, tempos_radix, label="Radix Sort")
    ax.plot(tamanhos, tempos_bucket, label="Bucket Sort")
    ax.set_xlabel("Tamanho do vetor")
    ax.set_ylabel("Tempo (s)")
    ax.set_title("Comparação de Algoritmos de Ordenação")
    ax.legend()
    ax.grid(True)

    plt.pause(0.7)

    tamanho += 1000