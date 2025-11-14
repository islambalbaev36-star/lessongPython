library = {
    "Фэнтези": {
        "Властелин колец": "Толкин",
        "Гарри Поттер и философский камень": "Роулинг",
        "Игра престолов": "Мартин"
    },
    "Научная фантастика": {
        "Марсианин": "Уир",
        "Гиперион": "Симмонс",
        "Солярис": "Лем"
    },
    "Классика": {
        "Анна Каренина": "Толстой",
        "Герой нашего времени": "Лермонтов",
        "Отцы и дети": "Тургенев"
    },
    "Детектив": {
        "Убийство в Восточном экспрессе": "Кристи",
        "Шерлок Холмс: Этюд в багровых тонах": "Дойл",
        "Девушка с татуировкой дракона": "Ларссон"
    },
    "Ужасы": {
        "Кладбище домашних животных": "Кинг",
        "Зов Ктулху": "Лавкрафт",
        "Психо": "Блох"
    },
    "Приключения": {
        "Белый Клык": "Лондон",
        "Путешествие к центру Земли": "Верн",
        "Робинзон Крузо": "Дефо"
    },
    "Комедия": {
        "Автостопом по галактике": "Адамс",
        "Горе от ума": "Грибоедов",
        "Записки юного врача": "Булгаков"
    }
}

def show_categories():
    print("Категории:")
    for category in library:
        print("-", category)

def add_book():
    category = input("Введите категорию: ")
    title = input("Введите название книги: ")
    author = input("Введите автора: ")
    if category not in library:
        library[category] = {}
    if title in library[category]:
        print("Книга уже есть в этой категории!")
    else:
        library[category][title] = author
        print("Книга добавлена.")

def delete_book():
    category = input("Введите категорию: ")
    title = input("Введите название книги: ")
    author = input("Введите автора: ")
    if category in library and title in library[category] and library[category][title] == author:
        del library[category][title]
        print("Книга удалена.")
    else:
        print("Такой книги нет.")

def find_book():
    title = input("Введите название книги: ")
    found = False
    for category, books in library.items():
        if title in books:
            print(f"Автор: {books[title]}, Категория: {category}")
            found = True
    if not found:
        print("Книга не найдена.")

def show_books_by_author():
    author = input("Введите автора: ")
    found = False
    for category, books in library.items():
        for title, book_author in books.items():
            if book_author == author:
                print(f"{title} (Категория: {category})")
                found = True
    if not found:
        print("Книг этого автора нет в библиотеке.")

def count_books():
    count = sum(len(books) for books in library.values())
    print(f"Общее количество книг: {count}")

while True:
    print("\n1. Показать категории")
    print("2. Добавить книгу")
    print("3. Удалить книгу")
    print("4. Найти книгу по названию")
    print("5. Показать все книги автора")
    print("6. Показать общее количество книг")
    print("0. Выход")
    choice = input("Выберите действие: ")
    if choice == "1":
        show_categories()
    elif choice == "2":
        add_book()
    elif choice == "3":
        delete_book()
    elif choice == "4":
        find_book()
    elif choice == "5":
        show_books_by_author()
    elif choice == "6":
        count_books()
    elif choice == "0":
        print("Выход из программы.")
        break
    else:
        print("Неверный выбор, попробуйте снова.")