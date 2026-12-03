def min_index(arr):
    n = len(arr)
    for i in range(0, n-1):
        min_idx = i
        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
            # temp = arr[i]
            # arr[i] = arr[min_idx]
            # arr[min_idx] = temp
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

def findInsertIdx(ary, data):
    findIdx = -1  # 초깃값은 없는 위치로
    for i in range(0, len(ary)):
        if ary[i] > data:
            findIdx = i
            break
    if findIdx == -1:  # 큰 값을 못찾음 == 제일 마지막 위치
        return len(ary)
    else:
        return findIdx

def insertionSort(ary):
    for i in range(1, len(ary)):
        insData = ary[i]
        insPos = findInsertIdx(ary[:i], insData)
        ary.insert(insPos, insData)
        del ary[i + 1]
    return ary

data = [7, 5, 11, 6, 9, 80000, 10, 6, 15, 12]

print('정렬 전 -->', data)
data = min_index(data)
print('정렬 후 -->', data)

testAry = []
insPos = findInsertIdx(testAry, 55)
print('삽입할 위치 -->' , insPos)

testAry = [33, 77, 88]
insPos = findInsertIdx(testAry, 55)
print('삽입할 위치 -->' , insPos)

testAry = [33, 55, 77, 88]
insPos = findInsertIdx(testAry, 100)
print('삽입할 위치 -->' , insPos)

data = [7, 5, 11, 6, 9, 80000, 10, 6, 15, 12]
print('삽입 정렬 전 -->', data)
data = insertionSort(data)
print('삽입 정렬 후 -->', data)