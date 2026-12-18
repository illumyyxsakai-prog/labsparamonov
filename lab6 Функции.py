def is_even(n):
    return n % 2 == 0

print(is_even(4))
print(is_even(7))

задание 2

def max_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

print(max_of_three(10, 25, 17))

задание 3

def repeat(text, n=2):
    return text * n

print(repeat("привет"))
print(repeat("ha", 3))

задание 4

def calculator(a, b, operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b == 0:
            return "Ошибка"
        return a / b
    else:
        return "Неизвестная операция"

print(calculator(10, 5, "+"))
print(calculator(10, 0, "/"))
