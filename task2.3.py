import math

n = int(input())

if n < 0:
    print("Ошибка")
else:
    result = math.factorial(n)
    print(result)