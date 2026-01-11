def count_vowels(text):
    vowels = "аеёиоуыэюяaeiou"
    count = 0
    for symbol in text.lower():
        if symbol in vowels:
            count += 1
    return count

user_text = input()
result = count_vowels(user_text)
print(result)