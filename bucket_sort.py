import time

def insertion_sort(bucket):
    for i in range(1, len(bucket)):
        key = bucket[i]
        j = i - 1
        while j >= 0 and bucket[j] > key:
            bucket[j + 1] = bucket[j]
            j -= 1
        bucket[j + 1] = key

def bucket_sort(arr):
    tic = time.time()
    n = len(arr)
    buckets = [[] for _ in range(n)]

    min_val = min(arr)
    max_val = max(arr)
    range_val = max_val - min_val

    for num in arr:
        bi = int(((num - min_val) / range_val) * (n - 1))
        buckets[bi].append(num)

    for bucket in buckets:
        insertion_sort(bucket)

    index = 0
    for bucket in buckets:
        for num in bucket:
            arr[index] = num
            index += 1

    toc = time.time()
    return toc - tic