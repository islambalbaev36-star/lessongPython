library ={
    "Роман": {"Война и мир": "Толстой", "Герой нашего времени":"Лермантов"},
    "Фантастика":{"Мастер и Маргарита": "Булгаков"},
    "Поэзии": {"Евгений Онегин": "Пушкин"},
    "Приключение":{},
}
req=input("1. Показать все категории и книги (вывести ввсе жанры и книги внутри них с авторами).\n2.Добавить книгу: название и автора книги.\n Если категории еще нет- создать ее.\n Если книга уже есть в этой категории - сообщить об этом.\n3. Удалить книгу: Пользователь вводит категорию и название книги.\n Если такой книги ент, вывести сообщение об ошибке.\n4. Найти книгу по названию: программа должна показать автора и категорию книги.\n5. Показать все книги определленного автора.\6. Показать общее количество книг в библиотеке.\n7. Выход из программа\nВыберите: ")
if req == '1':
    for category, books in library.items():
        print(category)
        if books:
            for title, author in books.items():
                print(title, author)
        else:
            print("нет книг в этом жанре")
elif req =='2':
    category = input("Введите жанр: ").title()
    title = input("Введите название книги: ").title()
    author = input("Введите автора: ").title()
    if category in library:
        library[category][title]=author
        print(library)
    elif category not in library:
        library[category]={}# создали новую категорию
    elif title in library[category]:
        print("Такая книга уже есть")
elif req =='3':
    category = input("Введите жанр: ").title()
    title = input("Введите название книги: ").title()
    if category in library and title in library:
        del library[category][title]
        print("Успешно удален")
    else:
        print('нет такой книги')
elif req =='4':
    title = input("Введите название книги: ")
    found = False
    for category, books in library.items():
        if title in books:
            print(f"Найдена: {title}-{books}")
            found = True
    if not found:
        print("нет такой книги")
elif req =='5':
    pass
elif req =='6':
    pass
elif req =='7':
    pass