s = "  Hello, world!  "
s = s.strip()
s = s.lower()
s = s.replace("morning", "killme")
print(s)

s = "python"
print(s.upper())
print(s[::-1])
print(s[::2])
print(len(s))

name = "Алексей"
surname = "Петров"
full_name = f"{name} {surname}"
print(full_name)
print(name[0] + "." + surname[0] + ".")
print(len(name + surname))
s = "zxcsfg"
print(s[1:5:2])
print(s[::-2])