numbers = [5, 3, 8, 1, 9, 2, 7, 4, 6]

max_num = numbers[0]
min_num = numbers[0]
total = 0

for num in numbers:
    if num > max_num:
        max_num = num
    if num < min_num:
        min_num = num
    total += num

print(f"Максимум: {max_num}")
print(f"Минимум: {min_num}")
print(f"Сумма: {total}")
print(f"По убыванию: {sorted(numbers, reverse=True)}")

задание 2

def remove_duplicates(lst):
    result = []
    for item in lst:
        if item not in result:
            result.append(item)
    return result

print(remove_duplicates([1, 2, 2, 3, 1, 4]))

задание 3

def flatten(matrix):
    result = []
    for row in matrix:
        for item in row:
            result.append(item)
    return result

print(flatten([[1, 2], [3, 4], [5, 6]]))

задание 4

squares = [i ** 2 for i in range(1, 11)]
print(squares)

words = ["кот", "питон", "код", "программа", "list"]
long_words = [w for w in words if len(w) > 4]
print(long_words)
