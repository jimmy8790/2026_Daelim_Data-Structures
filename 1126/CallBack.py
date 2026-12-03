# 재귀 호출

def callback(count):
    count -= 1
    if count == 0:
        print("Count reached zero, stopping recursion.")
        return
    print(f"Count is {count}, calling callback again.")
    callback(count)  # 재귀 호출
    print(f"Returning from callback with count {count}.")
    
# 재귀 깊이가 너무 깊어지면 RecursionError가 발생함

callback(10)  # 초기 호출

def addNumbers(start, end):
    if end <= start:
        return 0
    return end + addNumbers(start, end - 1)

print(addNumbers(1, 10))  


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))

def countDown(n) :
	if n == 0 :
		print('발사!!')
	else :
		print(n)
		countDown(n-1)

countDown(5)

def printStars(n):
    if n <= 0:
        return
    print('*' * n)

printStars(5)

def multiplication_rable():
    for i in range(1, 10):
        for j in range(1, 10):
            print(f"{i} * {j} = {i * j}")
        print()

multiplication_rable()

def fibo(n) :
	if n == 0 :
		return 0
	elif n == 1 :
		return 1
	else :
		return fibo(n-1) + fibo(n-2)

print('피보나치 수 --> 0 1 ', end='')
for i in range(2, 20) :
	print(fibo(i), end=' ')