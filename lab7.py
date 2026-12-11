for i in range(1, 11):
    print("5 *", i, "=", 5 * i)

sum = 0
for i in range(1, 51):
    if i % 2 == 0:
        sum += i
print(sum)

s = "ZXCsf4ik"
result = ""
for i in s:
    result = i + result
print(result)

sum = 0
while True:
    n = int(input("Введите число: "))
    if n == -1:
        break
    sum += n
print("Общая сумма:", sum)