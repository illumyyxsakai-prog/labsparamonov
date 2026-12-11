def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False
print(is_even(4))
print(is_even(5))

def max_of_three(a, b, c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c
print(max_of_three(5, 8, 3))

def repeat(text, n=2):
    return text * n
print(repeat("zxczxc"))
print(repeat("zxc", 3))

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
print(calculator(5, 3, "+"))
print(calculator(10, 0, "/"))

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
print(calculator(5, 3, "+"))
print(calculator(10, 0, "/"))
это функции