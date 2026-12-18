grade = int(input("Введите оценку от 1 до 10: "))

if grade >= 9:
    print("Отлично")
elif grade >= 7:
    print("Хорошо")
elif grade >= 5:
    print("Удовлетворительно")
else:
    print("Неудовлетворительно")

задание 2

a = int(input("Введите a: "))
b = int(input("Введите b: "))
c = int(input("Введите c: "))

if a >= b and a >= c:
    print(f"Наибольшее: {a}")
elif b >= a and b >= c:
    print(f"Наибольшее: {b}")
else:
    print(f"Наибольшее: {c}")

задание 3

login = input("Введите логин: ")
password = input("Введите пароль: ")

if login == "admin":
    if password == "1234":
        print("Добро пожаловать")
    else:
        print("Неверный пароль")
else:
    print("Пользователь не найден")
