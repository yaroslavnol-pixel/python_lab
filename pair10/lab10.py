# Завдання 1
class Person:
    def __init__(self, name):
        self.name = name

    def info(self):
        return f"Ім'я: {self.name}"


class Student(Person):
    def __init__(self, name, group):
        super().__init__(name)
        self.group = group
        self.grades = []

    def info(self):
        return f"Учень: {self.name}, група: {self.group}"

    def add_grade(self, grade):
        if isinstance(grade, int) and 1 <= grade <= 12:
            self.grades.append(grade)
            return True
        return False

    def average(self):
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)


s1 = Student("Anna Ivanenko", "IT-10")
s2 = Student("Ivan Petrenko", "IT-10")
print(s1.info())
print(s2.info())


# Завдання 2
class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def info(self):
        return f"Викладач: {self.name}, предмет: {self.subject}"


people = [
    Person("Ivan Komarov"),
    Student("Anna Ivanenko", "IT-10"),
    Student("Olha Sydorenko", "IT-11"),
    Teacher("Olena Kovalenko", "Python"),
]

for person in people:
    print(person.info())


# Завдання 3
class Course:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []

    def find_student(self, name):
        target = name.strip().lower()
        for student in self.students:
            if student.name.lower() == target:
                return student
        return None

    def add_student(self, student):
        if not isinstance(student, Student):
            print("Помилка: можна додавати лише об'єкти Student.")
            return False
        if self.find_student(student.name) is not None:
            print(f"Учень '{student.name}' уже є в курсі.")
            return False
        self.students.append(student)
        return True

    def remove_student(self, name):
        student = self.find_student(name)
        if student is not None:
            self.students.remove(student)
            return True
        return False

    def show_students(self):
        print(f"Курс: {self.title}")
        print(self.teacher.info())
        print("Студенти:")
        if not self.students:
            print("  (список порожній)")
            return
        for i, student in enumerate(self.students, start=1):
            print(f"  {i}. {student.info()}")

    def add_grade_to_student(self, name, grade):
        student = self.find_student(name)
        if student is None:
            print("Учня не знайдено.")
            return False
        if not student.add_grade(grade):
            print("Помилка: оцінка має бути цілим числом від 1 до 12.")
            return False
        return True

    def show_rating(self):
        print("Рейтинг:")
        if not self.students:
            print("  (немає студентів)")
            return
        ranked = sorted(self.students, key=lambda st: st.average(), reverse=True)
        for i, student in enumerate(ranked, start=1):
            print(f"  {i}. {student.name} — {student.average():.2f}")


demo_teacher = Teacher("Olena Kovalenko", "Python")
demo_course = Course("Python", demo_teacher)

demo_course.add_student(Student("Anna Ivanenko", "IT-10"))
demo_course.add_student(Student("Ivan Petrenko", "IT-10"))
demo_course.add_student(Student("Olha Sydorenko", "IT-11"))
demo_course.add_student(Student("Maksym Bondar", "IT-11"))
demo_course.add_student(Student("Anna Ivanenko", "IT-10"))
demo_course.remove_student("Maksym Bondar")
demo_course.show_students()


# Завдання 4
DATA_FILE = "course_data.txt"


def save_course(course, filename=DATA_FILE):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for student in course.students:
                grades_text = ",".join(str(g) for g in student.grades)
                print(f"{student.name};{student.group};{grades_text}", file=file)
        print("Дані збережено.")
    except OSError as error:
        print(f"Помилка збереження файла: {error}")


def load_course(course, filename=DATA_FILE):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                raw = line.strip()
                if not raw:
                    continue
                parts = raw.split(";")
                if len(parts) != 3:
                    print(f"Пропущено рядок {line_number}: неправильний формат.")
                    continue
                name, group, grades_text = parts
                if not name or not group:
                    print(f"Пропущено рядок {line_number}: порожнє ім'я або група.")
                    continue
                student = Student(name, group)
                if grades_text:
                    for grade_str in grades_text.split(","):
                        try:
                            grade_val = int(grade_str.strip())
                            if not student.add_grade(grade_val):
                                print(
                                    f"Рядок {line_number}: оцінка {grade_val} поза межами 1–12."
                                )
                        except ValueError:
                            print(
                                f"Рядок {line_number}: некоректна оцінка '{grade_str}'."
                            )
                course.add_student(student)
        print("Дані з файла завантажено.")
    except FileNotFoundError:
        print("Файл даних ще не існує. Починаємо з порожнім списком студентів.")
    except OSError as error:
        print(f"Помилка читання файла: {error}")


def run_menu():
    teacher = Teacher("Olena Kovalenko", "Python")
    course = Course("Навчальний курс Python", teacher)
    load_course(course)

    while True:
        print("\n1 - Показати курс")
        print("2 - Додати студента")
        print("3 - Видалити студента")
        print("4 - Знайти студента")
        print("5 - Виставити оцінку")
        print("6 - Показати рейтинг")
        print("7 - Зберегти дані")
        print("0 - Вихід")

        choice = input("Ваш вибір: ").strip()

        if choice == "1":
            course.show_students()

        elif choice == "2":
            name = input("Введіть ПІБ студента: ").strip()
            group = input("Введіть групу: ").strip()
            if not name or not group:
                print("Помилка: ПІБ і група не можуть бути порожніми.")
            elif course.add_student(Student(name, group)):
                print("Студента додано.")

        elif choice == "3":
            name = input("Введіть ПІБ студента для видалення: ").strip()
            if course.remove_student(name):
                print("Студента видалено.")
            else:
                print("Учня не знайдено.")

        elif choice == "4":
            name = input("Введіть ПІБ для пошуку: ").strip()
            student = course.find_student(name)
            if student:
                grades_view = student.grades if student.grades else "немає"
                print(
                    f"{student.info()} | Оцінки: {grades_view} | Середній бал: {student.average():.2f}"
                )
            else:
                print("Учня не знайдено.")

        elif choice == "5":
            name = input("Введіть ПІБ студента: ").strip()
            grade_input = input("Введіть оцінку (1–12): ").strip()
            try:
                grade = int(grade_input)
            except ValueError:
                print("Помилка: потрібно ввести ціле число.")
                continue
            if course.add_grade_to_student(name, grade):
                print("Оцінку виставлено.")

        elif choice == "6":
            course.show_rating()

        elif choice == "7":
            save_course(course)

        elif choice == "0":
            print("Вихід із програми.")
            break

        else:
            print("Невідомий пункт меню. Оберіть число від 0 до 7.")


if __name__ == "__main__":
    run_menu()