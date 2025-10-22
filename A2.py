a1 = [1, 2, 4, 5, 6, 7, 8, 10]
a2 = [2, 3, 5, 7, 10, 17, 21]

m = len(a1)
n = len(a2)
i, j = 0, 0

while i < m and j < n:
    if a1[i] < a2[j]:
        i += 1
    elif a2[j] < a1[i]:
        j += 1
    else:
        print(a2[j], end = ' ')
        j += 1
        i += 1
