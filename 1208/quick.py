def quickSort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quickSort(left) + middle + quickSort(right)

data = [7, 5, 11, 6, 9, 80000, 10, 6, 15, 12]

print('정렬 전 -->', data)
data_sorted = quickSort(data)
print('정렬 후 -->', data_sorted)