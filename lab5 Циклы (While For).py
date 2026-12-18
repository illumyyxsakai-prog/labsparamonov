for i in range(1, 11):
    print(f"7 * {i} = {7 * i}")

задание 2

total = 0

for i in range(1, 101):
    if i % 2 == 0:
        total += i

print(total)

задание 3

s = "Привет"
reversed_s = ""

for char in s:
    reversed_s = char + reversed_s

print(reversed_s)

задание 4

total = 0

while True:
    number = int(input("Введите число: "))
    if number == 0:
        break
    total += number

print(f"Сумма: {total}")

задание 5

for i in range(1, 6):
    if i == 3:
        continue
    if i == 5:
        break
    print(i)
