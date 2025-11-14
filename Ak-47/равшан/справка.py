# 
#with open('black_list.txt','w',encoding='utf-8') as file:
 #    file.read()
# 1.Добавление ученика. Запрашивает имя, возраст, балл и любимый предмет.
# Проверяет: длину имени (не более 16 и не менее 3 символов);
# После добавления сразу сохраняет обновлённый словарь в students.txt.
# 2.Удаление ученика. Запрашивает имя и удаляет его, если найден.
# После удаления записывает изменения в students.txt
# 3.Просмотр всех учеников. Выводит всех учеников построчно:
# Имя: Aman / Возраст: 16 лет
# Балл: 4.8 / Любимый предмет: Математика
# Загружает данные из файла перед показом (если файл существует). 
# 4.Изменение данных ученика. Запрашивает имя. Позволяет изменить:
# 1 — возраст
# 2 — балл
# 3 — любимый предмет
# После изменения данные сохраняются в students.txt
# 5.Выход из программы
import json
import os

FILENAME = "students.txt"

def load_students():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_students(students):
    with open(FILENAME, "w", encoding="utf-8") as f:
        json.dump(students, f, ensure_ascii=False, indent=4)

def add_student():
    name = input("Введите имя ученика: ").strip()
    if not (3 <= len(name) <= 16):
        print("Имя должно быть от 3 до 16 символов.")
        return
    age = input("Введите возраст: ").strip()
    score = input("Введите балл: ").strip()
    subject = input("Введите любимый предмет: ").strip()
    students = load_students()
    students[name] = {
        "age": age,
        "score": score,
        "subject": subject
    }
    save_students(students)
    print(f"Ученик {name} добавлен.")

def delete_student():
    name = input("Введите имя ученика для удаления: ").strip()
    students = load_students()
    if name in students:
        del students[name]
        save_students(students)
        print(f"Ученик {name} удалён.")
    else:
        print("Ученик не найден.")

def view_students():
    students = load_students()
    if not students:
        print("Список учеников пуст.")
        return
    for name, data in students.items():
        print(f"Имя: {name} / Возраст: {data['age']} лет")
        print(f"Балл: {data['score']} / Любимый предмет: {data['subject']}\n")

def edit_student():
    name = input("Введите имя ученика для изменения: ").strip()
    students = load_students()
    if name not in students:
        print("Ученик не найден.")
        return
    print("Что вы хотите изменить?")
    print("1 — возраст\n2 — балл\n3 — любимый предмет")
    choice = input("Выберите номер: ").strip()
    if choice == "1":
        new_age = input("Введите новый возраст: ").strip()
        students[name]["age"] = new_age
    elif choice == "2":
        new_score = input("Введите новый балл: ").strip()
        students[name]["score"] = new_score
    elif choice == "3":
        new_subject = input("Введите новый любимый предмет: ").strip()
        students[name]["subject"] = new_subject
    else:
        print("Неверный выбор.")
        return
    save_students(students)
    print(f"Данные ученика {name} обновлены.")

def main():
    while True:
        print("\nМеню:")
        print("1 — Добавить ученика")
        print("2 — Удалить ученика")
        print("3 — Просмотреть всех учеников")
        print("4 — Изменить данные ученика")
        print("5 — Выход")
        choice = input("Выберите действие: ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            delete_student()
        elif choice == "3":
            view_students()
        elif choice == "4":
            edit_student()
        elif choice == "5":
            print("Выход из программы.")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

if __name__ == "__main__":
    main()
        