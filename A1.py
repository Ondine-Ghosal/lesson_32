arr = [1, 4, 2, 5, 6, 9, 8, 7]
n = len(arr)

interval = n // 2

while interval != 0:
    for i in range(interval, n):
        temp = arr[i]
        j = i
        while j >= interval and arr[j - interval] > temp:
            arr[j] = arr[j - interval]
            j -= interval

        arr[j] = temp
    interval //= 2

print("Sorted array: ")
print(arr)