with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Первая строка\n")
    file.write("Вторая строка\n")
    file.write("Третья строка\n")

with open("notes.txt", "r", encoding="utf-8") as file:
    for i, line in enumerate(file, 1):
        print(f"{i}: {line.strip()}")

задание 2

def count_lines(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return sum(1 for _ in file)
    except FileNotFoundError:
        return "Файл не найден"

print(count_lines("notes.txt"))
print(count_lines("нет_такого.txt"))

задание 3

import json

students = [
    {"name": "Иван", "grade": 8},
    {"name": "Мария", "grade": 10}
]

with open("students.json", "w", encoding="utf-8") as file:
    json.dump(students, file, ensure_ascii=False, indent=4)

with open("students.json", "r", encoding="utf-8") as file:
    data = json.load(file)
    print(data)

задание 4

def word_count(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        return "Файл не найден"

    words = text.split()
    result = {}
    for word in words:
        word = word.lower().strip(".,!?;:\"'()-")
        if word in result:
            result[word] += 1
        else:
            result[word] = 1
    return result

print(word_count("notes.txt"))