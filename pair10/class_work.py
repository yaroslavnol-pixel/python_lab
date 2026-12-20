# Приклад 1
class Person:
    def __init__(self, name):
        self.name = name

person = Person("Ivan")
print(person.name)

# Приклад 2
class Student(Person):
    pass

class Teacher(Person):
    pass

student = Student("Anna")
teacher = Teacher("Olena")
print(student.name, teacher.name)

# Приклад 3
class Student(Person):
    def __init__(self, name, group):
        super().__init__(name)
        self.group = group

student = Student("Anna", "IT-10")
print(student.name, student.group)

# Приклад 4
class Person:
    def __init__(self, name):
        self.name = name

    def info(self):
        return f"Ім'я: {self.name}"

person = Person("Ivan")
print(person.info())

# Приклад 5
class Student(Person):
    def __init__(self, name, group):
        super().__init__(name)
        self.group = group

    def info(self):
        return f"Учень: {self.name}, група: {self.group}"

class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def info(self):
        return f"Викладач: {self.name}, предмет: {self.subject}"

print(Student("Anna", "IT-10").info())
print(Teacher("Olena", "Python").info())

# Приклад 6
people = [
    Person("Ivan"),
    Student("Anna", "IT-10"),
    Teacher("Olena", "Python")
]
for person in people:
    print(person.info())

# Приклад 7
class Course:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []

teacher = Teacher("Olena", "Python")
course = Course("Основи Python", teacher)

# Приклад 8-11
class Course:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def remove_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                self.students.remove(student)
                return True
        return False

    def find_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                return student
        return None

    def show_students(self):
        if not self.students:
            print("Список студентів порожній.")
            return
        for i, student in enumerate(self.students, start=1):
            print(f"{i}. {student.info()}")

    def average_rating(self):
        if len(self.students) == 0:
            return 0
        total = 0
        for student in self.students:
            total += student.average()
        return total / len(self.students)

course = Course("Основи Python", teacher)
course.add_student(Student("Anna", "IT-10"))
course.add_student(Student("Ivan", "IT-10"))
course.show_students()

print(course.remove_student("Ivan"))
course.show_students()

found = course.find_student("Anna")
if found:
    print(found.info())
else:
    print("Учня не знайдено.")

# Приклад 12
while True:
    print("\n1 - Додати студента")
    print("2 - Показати студентів")
    print("3 - Знайти студента")
    print("0 - Вихід")
    choice = input("Ваш вибір: ").strip()

    if choice == "1":
        name = input("ПІБ: ").strip()
        group = input("Група: ").strip()
        course.add_student(Student(name, group))
    elif choice == "2":
        course.show_students()
    elif choice == "3":
        name = input("ПІБ для пошуку: ").strip()
        student = course.find_student(name)
        if student:
            print(student.info())
        else:
            print("Учня не знайдено.")
    elif choice == "0":
        break
    else:
        print("Невідомий пункт меню.")