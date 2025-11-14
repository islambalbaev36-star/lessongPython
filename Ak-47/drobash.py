
# В кинотеатре показываются фильмы, у каждого фильма есть:
# название, цена билета, возрастное ограничение.
# Программа должна предоставлять меню:
usl ="""
1. Показать список фильмов (с ценами и возрастными ограничениями) •
2. Купить билет на фильм (пользователь вводит имя и возраст).
Если возраст меньше минимального - билет не продаётся.
У одного зрителя может быть только один билет.
3. Отменить билет по имени зрителя.
4. Показать все купленные билеты (имя, возраст зрителя, фильм, цена).
5. Посчитать общую выручку кинотеатра.
6. Выйти из программы."""
movies = {
"Интерстеллар": (300, 12),
"Начало": (250, 16),
"Матрица": (200, 16),
"Аватар": (350, 12),
}
print(usl)
tickets ={}
while True:
    req = input("Выберите действие:")
    if req == '1':
        for movie, price in movies.items():
            print(f'{movie}:{price[0]}сом цена билета,от:{price[1]}лет')
    elif req == '2':
        name = input("Ведите свое имя:")
        if name in tickets:
            print(f'У этого чела{name}есть билет')
        else:
            age = int(input("Введите свой возраст:"))    
        movie = input("Ведите название филма:")
        if movie in movies:
            price,min_age = movies[movie]
            if age >= min_age:
                tickets[name] = (movie,price,min_age)
                print(tickets)
            else:
                print("Есть ограчение возраста,фильм от",min_age)
        else:   
            print("Нет такого фильма")  
    elif req == "3":
        viewer = input("Введите имя зрителя для отмены билета: ")
        if viewer in tickets:
                del tickets[viewer]
                print("Билет отменён.")
        else:
                print("У этого зрителя нет билета.")
    elif req == "4":
        if not tickets:
                print("Нет купленных билетов.")
        else:
                print("Купленные билеты:")
                for viewer, (age, film, price) in tickets.items():
                    print(f"{viewer}, {age} лет, фильм: {film}, цена: {price} руб.")
    elif req == "5":
        total = sum(ticket[2] for ticket in tickets.values())
        print("Общая выручка кинотеатра:", total, "руб.")
    elif req == "6":
            print("Выход из программы.")
            break
    else:
        print("Некорректный выбор.")     




