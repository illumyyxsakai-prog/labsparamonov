students = [
    {"name": "Денис", "grade": 8},
    {"name": "Ольга", "grade": 10},
    {"name": "Никита", "grade": 6},
    {"name": "Екатерина", "grade": 9}
]
best = students[0]
for student in students:
    if student["grade"] > best["grade"]:
        best = student
print("Лучший учащийся:", best["name"])

total = 0
for student in students:
    total += student["grade"]
print("Средний балл:", total / len(students))

for student in students:
    if student["grade"] > 7:
        print(student["name"])

def count_words(text):
    words = text.split()
    result = {}
    for word in words:
        if word in result:
            result[word] += 1
        else:
            result[word] = 1
    return result

print(count_words("дом машина дом дом машина"))