# Завдання 1
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def info(self):
        print(f"{self.width} × {self.height}: площа = {self.area()}, периметр = {self.perimeter()}")


rect1 = Rectangle(5, 3)
rect2 = Rectangle(10, 4)

rect1.info()
rect2.info()


# Завдання 2
class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if 1 <= grade <= 12:
            self.grades.append(grade)
        else:
            print(f"Оцінка {grade} не додається.")

    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"{self.name}: {self.grades}, середній = {self.average():.2f}"


student_test = Student("Ivan Petrenko")
student_test.add_grade(10)
student_test.add_grade(12)
student_test.add_grade(15)
student_test.add_grade(9)
print(student_test)


# Завдання 3
s1 = Student("Anna")
for g in [10, 11, 11]:
    s1.add_grade(g)

s2 = Student("Ivan")
for g in [9, 10]:
    s2.add_grade(g)

s3 = Student("Olha")
for g in [12, 11, 11]:
    s3.add_grade(g)

s4 = Student("Dmytro")
for g in [8, 9, 10]:
    s4.add_grade(g)

s5 = Student("Kateryna")
for g in [11, 12, 11]:
    s5.add_grade(g)

students = [s1, s2, s3, s4, s5]

for st in students:
    print(f"{st.name} — {st.average():.2f}")

max_avg = students[0].average()
for st in students:
    if st.average() > max_avg:
        max_avg = st.average()

print("Найкращий результат:")
for st in students:
    if st.average() == max_avg:
        print(f"{st.name} — {st.average():.2f}")


# Завдання 4
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
        else:
            print(f"Помилка: некоректна сума поповнення {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            print(f"Помилка: некоректна сума зняття {amount}")
        elif amount > self.balance:
            print(f"Помилка: недостатньо коштів для -{amount}")
        else:
            self.balance -= amount

    def info(self):
        print(f"{self.owner}: баланс {self.balance}")


acc1 = BankAccount("Ivan", 1000)
acc2 = BankAccount("Olha", 700)

acc1.deposit(500)
acc1.withdraw(300)
acc1.withdraw(2000)
acc1.deposit(-50)

acc2.withdraw(200)
acc2.deposit(100)
acc2.withdraw(0)

acc1.info()
acc2.info()

# додаткове завдання

filename = "students.txt"

with open(filename, "w", encoding="utf-8") as file:
    for st in students:
        grades_str = ",".join(str(g) for g in st.grades)
        file.write(f"{st.name};{grades_str}\n")

restored_students = []
try:
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            parts = line.split(";")
            name = parts[0]
            new_student = Student(name)
            if len(parts) > 1 and parts[1]:
                for g_str in parts[1].split(","):
                    new_student.add_grade(int(g_str))
            restored_students.append(new_student)

    for st in restored_students:
        print(st)
except FileNotFoundError:
    print("Помилка: файл не знайдено.")
except ValueError:
    print("Помилка: некоректний формат оцінок у файлі.")