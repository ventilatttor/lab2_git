n = int(input())
numbers = list(map(int, input().split()))

if n > 0 and len(numbers) == n:
    min_num = numbers[0]
    for num in numbers:
        if num < min_num:
            min_num = num
    print(min_num)
else:
    print("Ошибка ввода")