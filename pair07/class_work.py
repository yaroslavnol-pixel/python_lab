with open("hello.txt", "w", encoding="utf-8") as file:
    file.write("Привіт, Python!\n")

with open("log.txt", "w", encoding="utf-8") as file:
    file.write("Перший запуск\n")

with open("log.txt", "a", encoding="utf-8") as file:
    file.write("Новий запис\n")

with open("hello.txt", "r", encoding="utf-8") as file:
    text = file.read()
print(text)

with open("text.txt", "r", encoding="utf-8") as file:
    text = file.read()
print(text)
print("Символів:", len(text))

with open("text.txt", "r", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(f"{number}: {line.strip()}")

with open("text.txt", "r", encoding="utf-8") as file:
    for line in file:
        clean_line = line.strip()
        print(clean_line)

with open("students.txt", "r", encoding="utf-8") as file:
    for line in file:
        name, score = line.strip().split(";")
        print(name, int(score))

line = "Anna;Python;11"
name, subject, grade = line.split(";")
print("Учень:", name)
print("Предмет:", subject)
print("Оцінка:", int(grade))

selected = []
with open("students.txt", "r", encoding="utf-8") as file:
    for line in file:
        name, score = line.strip().split(";")
        score = int(score)
        if score > 80:
            selected.append([name, score])
print(selected)

students = [
    ["Anna", 91],
    ["Ivan", 84],
    ["Olha", 97]
]
students.sort(key=lambda student: student[1], reverse=True)
for student in students:
    print(student[0], student[1])

students = [
    ["Olha", 97],
    ["Anna", 91],
    ["Ivan", 84]
]
with open("result.txt", "w", encoding="utf-8") as file:
    for name, score in students:
        print(f"{name};{score}", file=file)
print("Звіт result.txt створено.")