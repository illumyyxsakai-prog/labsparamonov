import json
import math

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Делить на ноль нельзя"
    except TypeError:
        return "Неправильный тип данных"

print(safe_divide(20, 4))
print(safe_divide(20, 0))
print(safe_divide(20, "xyz"))
print(safe_divide("20", 4))

while True:
    try:
        n = int(input("Введите целое число: "))
        break
    except ValueError:
        print("Введено не число, повторите попытку")

print("Квадрат числа", n, "равен", n ** 2)

def read_json(filename):
    try:
        f = open(filename, "r")
        data = json.load(f)
        f.close()
        return data
    except FileNotFoundError:
        return "Такой файл не существует"
    except:
        return "Ошибка в формате JSON"

class NegativeNumberError(Exception):
    pass

def square_root(n):
    if n < 0:
        raise NegativeNumberError("Число должно быть положительным")
    return math.sqrt(n)

print(square_root(16))