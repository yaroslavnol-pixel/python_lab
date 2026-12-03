def task_1():
    with open("text.txt", "r", encoding="utf-8") as file:
        lines = [line.rstrip("\r\n") for line in file]

    line_count = len(lines)
    word_count = sum(len(line.split()) for line in lines)
    char_count = sum(len(line) for line in lines)

    longest_idx = 0
    longest_line = ""
    for idx, line in enumerate(lines, start=1):
        if len(line) > len(longest_line):
            longest_line = line
            longest_idx = idx

    print(f"Рядків: {line_count}")
    print(f"Слів: {word_count}")
    print(f"Символів: {char_count}")
    print(f"Найдовший рядок: №{longest_idx}, {len(longest_line)} символів")
    print(f"Текст: {longest_line}")


def task_2():
    query = input("Фрагмент: ").strip().lower()
    found = False

    with open("text.txt", "r", encoding="utf-8") as file:
        for idx, line in enumerate(file, start=1):
            clean_line = line.rstrip("\r\n")
            if query and query in clean_line.lower():
                print(f"{idx}: {clean_line}")
                found = True

    if not found:
        print("Збігів не знайдено.")


def task_3():
    selected = []

    with open("students.txt", "r", encoding="utf-8") as file:
        for line in file:
            clean_line = line.strip()
            if not clean_line:
                continue
            name, score_str = clean_line.split(";")
            score = int(score_str)
            if score > 80:
                selected.append((name, score))

    selected.sort(key=lambda item: item[1], reverse=True)

    with open("result.txt", "w", encoding="utf-8") as file:
        for name, score in selected:
            print(f"{name};{score}", file=file)


def read_grades(filename):
    grades_by_student = {}

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            clean_line = line.strip()
            if not clean_line:
                continue
            name, subject, grade_str = clean_line.split(";")
            grade = int(grade_str)
            if name not in grades_by_student:
                grades_by_student[name] = []
            grades_by_student[name].append(grade)

    return grades_by_student


def calculate_averages(grades_by_student):
    results = []
    for name, grades in grades_by_student.items():
        avg = sum(grades) / len(grades)
        results.append((name, len(grades), avg))

    results.sort(key=lambda item: item[2], reverse=True)
    return results


def write_report(filename, results):
    with open(filename, "w", encoding="utf-8") as file:
        for name, count, avg in results:
            print(f"{name} - оцінок: {count} - середній: {avg:.2f}", file=file)

        if results:
            max_avg = results[0][2]
            best_students = [name for name, _, avg in results if abs(avg - max_avg) < 1e-9]
            best_names = " та ".join(best_students)
            print(f"Найкращий результат: {best_names} - {max_avg:.2f}", file=file)


def task_4():
    grades_by_student = read_grades("grades.csv")
    results = calculate_averages(grades_by_student)
    write_report("report.txt", results)


if __name__ == "__main__":
    task_1()
    print("-" * 20)
    task_2()
    print("-" * 20)
    task_3()
    task_4()