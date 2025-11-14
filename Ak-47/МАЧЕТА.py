мjournal = {
    "Алиса": {"математика": [5, 4, 5], "русский": [4, 4, 3]},
    "Бек": {"математика": [3, 2, 4], "русский": [5, 5, 5]},
    "Дана": {"математика": [5, 5, 5], "русский": [4, 5, 4]}
}
def analyze_journal(journal):
    # Запрашиваем имя ученика у пользователя
    student_name = input("Введите имя ученика: ")
    
    # Проверяем, есть ли ученик в журнале
    if student_name not in journal:
        print("Ученика нет в журнале")
        return
    
    # Получаем оценки ученика
    subjects = journal[student_name]
    
    # Словарь для хранения средней оценки по каждому предмету
    average_grades = {}
    total_sum = 0
    total_count = 0
    
    # Вычисляем средние оценки по предметам
    for subject, grades in subjects.items():
        average = sum(grades) / len(grades)
        average_grades[subject] = average
        total_sum += sum(grades)
        total_count += len(grades)
    
    # Вычисляем общую среднюю оценку
    overall_average = total_sum / total_count
    
    # Выводим результаты
    print(f"Средние оценки для {student_name}:")
    for subject, average in average_grades.items():
        print(f"{subject}: {average:.2f}")
    
    print(f"Общая средняя оценка: {overall_average:.2f}")
    
    # Определяем категорию ученика
    if overall_average >= 4.5:
        print("Отличник")
    elif overall_average >= 3:
        print("Хорошист")
    else:
        print("Нужно подтянуть учёбу")

# Пример использования функции
mjournal = {
    "Алиса": {"математика": [5, 4, 5], "русский": [4, 4, 3]},
    "Бек": {"математика": [3, 2, 4], "русский": [5, 5, 5]},
    "Дана": {"математика": [5, 5, 5], "русский": [4, 5, 4]}
}

analyze_journal(mjournal)






