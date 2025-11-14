students = {
    "Балбаев Ислам": {
        "group": "ПКС-01-25",
        "age": "20",
        "subjects": {
            "База": {"teacher": "Эдзен агай", "marks": [5, 5, 5]},
            "ООП": {"teacher": "Эдзен агай", "marks": [5, 5, 5]}
        }
    },
    "Турматова Даткайим": {
        "group": "ПКС-01-25",
        "age": "18",
        "subjects": {
            "Базы данных": {"teacher": "Эдзен агай", "marks": [3, 2, 2]},
            "ООП": {"teacher": "Эдзен агай", "marks": [2, 3, 2]}
        }
    },
    "Кадыров Ахмед": {
        "group": "ПКС-01-25",
        "age": "18",
        "subjects": {
            "Базы данных": {"teacher": "Эдзен агай", "marks": [5, 5, 5]},
            "ООП": {"teacher": "Эдзен агай", "marks": [5, 5, 5]}
        }
    }
}



def add_student():
    name = input("Введите имя ученика: ")
    if name in students:
        print("Ученик уже есть.")
        return
    group = input("Введите группу: ")
    age = input("Введите возраст: ")
    students[name] = {"group": group, "age": age, "subjects": {}}
    print("Ученик добавлен.")

def add_subject():
    name = input("Введите имя ученика: ")
    if name in students:
        subject = input("Введите название предмета: ")
        teacher = input("Введите имя преподавателя: ")
        if subject in students[name]["subjects"]:
            print("Предмет уже есть.")
        else:
            students[name]["subjects"][subject] = {"teacher": teacher, "marks": []}
            print("Предмет добавлен.")
    else:
        print("Такого ученика нет.")

def add_mark():
    name = input("Введите имя ученика: ")
    if name in students:
        subject = input("Введите название предмета: ")
        if subject in students[name]["subjects"]:
            mark = input("Введите оценку: ")
            if mark.isdigit():
                students[name]["subjects"][subject]["marks"].append(int(mark))
                print("Оценка добавлена.")
            else:
                print("Некорректная оценка.")
        else:
            print("У ученика нет такого предмета.")
    else:
        print("Такого ученика нет.")

def show_student_subjects():
    name = input("Введите имя ученика: ")
    if name in students:
        for subject in students[name]["subjects"]:
            marks = students[name]["subjects"][subject]["marks"]
            print(subject, ":", marks)
    else:
        print("Такого ученика нет.")

def student_average(name):
    if name not in students:
        print("Такого ученика нет.")
        return 0
    total = 0
    count = 0
    for subject in students[name]["subjects"]:
        marks = students[name]["subjects"][subject]["marks"]
        for m in marks:
            total += m
            count += 1
    if count == 0:
        print("Нет оценок.")
        return 0
    avg = total / count
    print("Средняя оценка:", avg)
    return avg

def class_average():
    total = 0
    count = 0
    for name in students:
        for subject in students[name]["subjects"]:
            marks = students[name]["subjects"][subject]["marks"]
            for m in marks:
                total += m
                count += 1
    if count == 0:
        print("Нет оценок в классе.")
        return
    avg = total / count
    print("Общая средняя оценка по классу:", avg)

def top_students():
    group = input("Введите группу: ")
    best_name = ""
    best_avg = 0
    for name in students:
        if students[name]["group"] == group:
            avg = student_average_no_print(name)
            if avg > best_avg:
                best_avg = avg
                best_name = name
    if best_name != "":
        print("Топ-студент группы", group, ":", best_name, "с оценкой", best_avg)
    else:
        print("Нет студентов в этой группе.")

def student_average_no_print(name):
    if name not in students:
        return 0
    total = 0
    count = 0
    for subject in students[name]["subjects"]:
        marks = students[name]["subjects"][subject]["marks"]
        for m in marks:
            total += m
            count += 1
    if count == 0:
        return 0
    avg = total / count
    return avg

def expel_students():
    for name in students:
        avg = student_average_no_print(name)
        if avg < 3 and avg > 0:
            print ("Студент", name, "подлежит отчислению (средний балл:",avg,")")
                  

while True:
    print("\nМеню:\n1-Показать всех учеников\n2-Добавить ученика\n3-Добавить предмет ученику\n4-Добавить оценку по предмету ученика\n5-Показать все предметы и оценки ученика\n6-Посчитать среднюю оценку ученика\n7-Посчитать общую среднюю оценку по классу\n8-Топ-студент группы\n9-Кто подлежит отчислению\n0-Выход")
    choice = input("Выберите действие: ")

    if choice == "1":
        for name in students:
            print(name, "(группа:", students[name]["group"], ", возраст:", students[name]["age"], ")")
    elif choice == "2":
        add_student()
    elif choice == "3":
        add_subject()
    elif choice == "4":
        add_mark()
    elif choice == "5":
        show_student_subjects()
    elif choice == "6":
        name = input("Введите имя ученика: ")
        student_average(name) 
    elif choice == "7":
        class_average()
    elif choice == "8":
        top_students()
    elif choice == "9":
        expel_students()
    elif choice == "0":
        print("Выход из программы.")
        break
    else:
        print("Некорректный выбор.")
        
