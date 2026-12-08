# 순차 검색
# 이진 검색
# 트리 검색

def seqSerarch(arr, target):
    pos = -1
    size = len(arr)
    print('순차 검색')
    for i in range(size):
        if arr[i] == target:
            pos = i
            break
    return pos

def BinSerarch(arr, target):
    pos = -1
    size = len(arr)
    print('이진 검색')
    start = 0
    end = size - 1
    while start <= end:
        mid = (start + end) // 2
        if arr[mid] == target:
            pos = mid
            break
        elif arr[mid] > target:
            end = mid - 1
        else:
            start = mid + 1
    return pos

data = [7, 5, 11, 6, 9, 80000, 10, 6, 15, 12]
data_sorted = sorted(data)

print('정렬된 데이터:', data_sorted)

target = (int(input('검색할 값 입력 --> ')))
searchPos = seqSerarch(data, target)

if searchPos == -1:
    print('검색 실패')
else:
    print('찾는 값은 {}번째 위치에 있음'.format(searchPos + 1))

searchPos = BinSerarch(data_sorted, target)
if searchPos == -1:
    print('검색 실패')
else:
    print('찾는 값은 {}번째 위치에 있음'.format(searchPos + 1))
