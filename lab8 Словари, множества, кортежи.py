students = [
    {"name": "Иван", "grade": 8},
    {"name": "Мария", "grade": 10},
    {"name": "Алексей", "grade": 6},
    {"name": "Анна", "grade": 9}
]

best_student = max(students, key=lambda s: s["grade"])
print(f"Лучший студент: {best_student['name']}")

average = sum(s["grade"] for s in students) / len(students)
print(f"Средняя оценка: {average}")

good_students = [s["name"] for s in students if s["grade"] > 7]
print(f"Студенты выше 7: {good_students}")

задание 2

def count_words(text):
    words = text.split()
    result = {}
    for word in words:
        if word in result:
            result[word] += 1
        else:
            result[word] = 1
    return result

print(count_words("кот кот собака кот собака"))

задание 3

a = [1, 2, 3, 4, 5, 6]
b = [4, 5, 6, 7, 8, 9]

set_a = set(a)
set_b = set(b)

print(f"Общие: {set_a & set_b}")
print(f"Только в a: {set_a - set_b}")
print(f"Все уникальные: {set_a | set_b}")

задание 4

def invert_dict(d):
    result = {}
    for key, value in d.items():
        result[value] = key
    return result

print(invert_dict({"a": 1, "b": 2, "c": 3}))