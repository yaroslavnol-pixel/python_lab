# 1
try:
    number = int(input("Число: "))
    print("Ви ввели:", number)
except ValueError:
    print("Помилка: введіть ціле число.")

# 2
try:
    a = float(input("A: "))
    b = float(input("B: "))
    print("Результат:", a / b)
except ValueError:
    print("Потрібно ввести числа.")
except ZeroDivisionError:
    print("На нуль ділити не можна.")

# 3
numbers = [10, 20, 30]
try:
    index = int(input("Індекс: "))
    print(numbers[index])
except ValueError:
    print("Індекс повинен бути цілим числом.")
except IndexError:
    print("Такого індексу немає.")

# 4
prices = {
    "apple": 35,
    "banana": 52
}
product = input("Товар: ")
try:
    print("Ціна:", prices[product])
except KeyError:
    print("Товар не знайдено.")
print("Через get():", prices.get(product, "немає даних"))

# 5
try:
    with open("data.txt", "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("Файл data.txt не знайдено.")

# 6
try:
    a = int(input("A: "))
    b = int(input("B: "))
    result = a / b
except ValueError:
    print("A і B повинні бути цілими числами.")
except ZeroDivisionError:
    print("B не може дорівнювати нулю.")
else:
    print("Результат:", result)

# 7
try:
    age = int(input("Вік: "))
except ValueError:
    print("Некоректне число.")
else:
    print("Дані прийнято.")
    print("Через 5 років:", age + 5)

# 8
try:
    file = open("data.txt", "r", encoding="utf-8")
    print(file.read())
except FileNotFoundError:
    print("Файл не знайдено.")
else:
    file.close()
finally:
    print("Спробу роботи з файлом завершено.")

# 9
def safe_int_input(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Введіть ціле число.")

count = safe_int_input("Кількість: ")
print("Кількість:", count)

# 10
def check_age(age_value):
    if age_value < 0 or age_value > 120:
        raise ValueError("Некоректний вік.")
    return age_value

try:
    age = int(input("Вік: "))
    check_age(age)
    print("Вік прийнято.")
except ValueError as err_age:
    print("Помилка:", err_age)

# 11
def input_grade():
    while True:
        try:
            grade_value = int(input("Оцінка 1..12: "))
            if grade_value < 1 or grade_value > 12:
                raise ValueError("Оцінка поза діапазоном.")
            return grade_value
        except ValueError as err_grade:
            print("Помилка:", err_grade)

grade = input_grade()
print("Прийнято:", grade)

# 12
def show_menu():
    print("1 - Додати")
    print("2 - Переглянути")
    print("0 - Вихід")

while True:
    show_menu()
    try:
        choice = int(input("Ваш вибір: "))
        if choice not in [0, 1, 2]:
            raise ValueError("Невідомий пункт меню.")
    except ValueError as err_menu:
        print("Помилка:", err_menu)
        continue
    if choice == 0:
        print("Завершення програми.")
        break
    elif choice == 1:
        print("Додавання даних...")
    elif choice == 2:
        print("Перегляд даних...")