s = "  Hello, World!  "

s = s.strip()
s = s.lower()
s = s.replace("world", "python")
print(s)

задание 2

s = "python"

print(s.upper())
print(s[::-1])
print(s[::2])
print(len(s))

задание 3

first_name = "Иван"
last_name = "Иванов"

full_name = f"{first_name} {last_name}"
print(full_name)

initials = f"{first_name[0]}.{last_name[0]}."
print(initials)

count = len(first_name + last_name)
print(count)
