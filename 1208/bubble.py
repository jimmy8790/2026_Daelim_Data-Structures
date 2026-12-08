def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

data = [7, 5, 11, 6, 9, 80000, 10, 6, 15, 12]

print('정렬 전 -->', data)
data_sorted = bubble_sort(data)
print('정렬 후 -->', data_sorted)