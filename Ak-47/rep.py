#Задача:Система управление коледжем
#Ты пишешь програму ,которая помогает коледжу управлять студентами,предметами и оценками.
#Система должна уметь.
def add_students(students):
    name =input("Выведи имя:").titly().strip()
    group = input("Введите название группы:").strip()
    try:
        age = int (input("Введите возраст :"))
    except ValueError:
        print("Пишите только цифры")
        return
    if name in students:
        print("Такое уже сушествует ")
        return
    students[name]={'группа':group,"возраст":age}

def add_subject(students, subject):
    name = input ("Введите название придмета:").title().strip()
    teacher = input("Введите имя фамилия препода:").title().strip()
    if name in subjects:
        print("Такое уже сушествует ")
        return
    subjects[name]=teacher
    print(f"Предмет:{name}Препод:{teacher}")
    

def add_mark(students,subject):
    pass
def show_student_info(students):
    pass
def expel_students(students):
    pass
students={}
students={}
while True:
    print("""
    1.Регистрировать студентов(имя, групы, возраст).
    2.Добавлять предметы (Название ,предподаватель).
    3.Назначать оценки студентам по предметам.
    4.Вычеслять средний балл каждого студента .
    5.Показывать топ-студентовгруппы.
    6.Проверять,кто подлежить отчислению(если средний балл<50).""")
    choice=int(input("Выберите действие:"))
    if choice==1:
        add_students(students)
    elif choice==2:
        add_subject (subjects)
    elif choice==3:
        add_mark (students,subject)
    elif choice==4:
        show_student_info (students)
    elif choice==5:
        show_student_info (students)
    elif choice==6:
        expel_students (students)
    elif choice==0:
        print("Выход из системы")           





