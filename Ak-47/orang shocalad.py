#Напиши програму <<Список дел>>.
#Пользователь может:
tasks = {}#"задача":"статус"
while True:
    print("""
#1.Посмотреть список дел.
#2.Добавить новое дело.
#3.Удалить дело по названию.
#4.Отметить дело как выполненое.
#5. Выйти.""")
    req = input("Выберите действие:")

    if req =="1":
       if task:
           print("Ваши дела:")
           for task,status in tasks.items():
               print(f"{tasks} - {status}")
       else:
            print("Список пуст")
    elif req == '2':
        task = input("Введите новое дело: ").title()
        if task in tasks: 
            print("Такое уже есть :")
        else:
            tasks[task]="Не выпольнено"
            print(f"Дело '{task}' добавлено.Статутс-{tasks[task]}")
    elif req == '3':
        task = input("Введите дело для удаления: ").title()
        if task in tasks:
            del tasks[task]
            print(f"Дело '{task}' удалено.")
        else:
            print("Такого дела нет.")
        if req == '4':
             task = input("Введите дело для отметки: ")
        if task in tasks:
            tasks[task] = True
            print(f"Дело '{task}' отмечено как выполненное.")
        else:
            print("Такого дела нет.")
         
    elif req == '5':
             print("Выход из программы...")

        
    