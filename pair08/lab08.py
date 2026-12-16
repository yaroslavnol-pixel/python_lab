# 1
try:
    a = float(input("A: "))
    b = float(input("B: "))
    op = input("Операція (+, -, *, /): ").strip()
    if op == "+":
        print("Результат:", a + b)
    elif op == "-":
        print("Результат:", a - b)
    elif op == "*":
        print("Результат:", a * b)
    elif op == "/":
        print("Результат:", a / b)
    else:
        print("Помилка: невідома операція.")
except ValueError:
    print("Помилка: потрібно ввести числа.")
except ZeroDivisionError:
    print("Помилка: на нуль ділити не можна.")

# 2
def input_grade():
    while True:
        try:
            grade = int(input("Оцінка: "))
            if grade < 1 or grade > 12:
                raise ValueError("оцінка повинна бути від 1 до 12.")
            return grade
        except ValueError as error:
            if "invalid literal" in str(error):
                print("Помилка: потрібно ввести ціле число.")
            else:
                print("Помилка:", error)

accepted_grade = input_grade()
print("Прийнято:", accepted_grade)

# 3
students = ["Коваленко Анна", "Мельник Іван", "Шевченко Марія", "Бондар Назар"]
grades = {
    "Математика": 10,
    "Фізика": 9,
    "Інформатика": 12,
    "Історія": 11
}

try:
    choice = int(input("1 - учень, 2 - предмет: "))
    if choice == 1:
        try:
            index = int(input("Індекс: "))
            print("Учень:", students[index])
        except ValueError:
            print("Помилка: індекс повинен бути цілим числом.")
        except IndexError:
            print("Помилка: учня з таким індексом немає.")
    elif choice == 2:
        subject = input("Назва предмета: ").strip()
        try:
            print("Оцінка:", grades[subject])
        except KeyError:
            print("Помилка: такого предмета немає у словнику.")
    else:
        print("Помилка: невідомий пункт меню.")
except ValueError:
    print("Помилка: пункт меню повинен бути цілим числом.")

# 4
valid_records = []
skipped_count = 0

try:
    with open("students.txt", "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            raw = line.strip()
            if not raw:
                continue
            parts = raw.split(";")
            if len(parts) != 2:
                print(f"Рядок {line_number} пропущено: неправильний формат рядка.")
                skipped_count += 1
                continue
            name, score_str = parts[0].strip(), parts[1].strip()
            try:
                score = int(score_str)
            except ValueError:
                print(f"Рядок {line_number} пропущено: бал не є числом.")
                skipped_count += 1
                continue
            if score < 0 or score > 100:
                print(f"Рядок {line_number} пропущено: бал поза діапазоном.")
                skipped_count += 1
                continue
            valid_records.append((name, score))
except FileNotFoundError:
    print("Помилка: файл students.txt не знайдено.")
else:
    valid_records.sort(key=lambda item: item[1], reverse=True)
    with open("report.txt", "w", encoding="utf-8") as report:
        for name, score in valid_records:
            report.write(f"{name};{score}\n")
    print("Правильних записів:", len(valid_records))
    print("Пропущено:", skipped_count)
    print("Створено report.txt")