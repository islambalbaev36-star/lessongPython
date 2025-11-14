cinema = {
    "Аватар": {"цена": 400, "места": 5},
    "Дюна": {"цена": 350, "места": 3},
    "Шрек": {"цена": 200, "места": 10},
    "Чебурашка": {"цена": 250, "места": 4}
}

def cinema_booking(cinema):
    basket = []
    total_price = 0

    while True:
        movie = input("Введите название фильма (или 'выход' для завершения): ").strip().title()
        
        if movie.lower() == 'выход':
            break
        
        if movie not in cinema:
            print("Такого фильма нет в кинотеатре.")
            continue
        
        if cinema[movie]["места"] <= 0:
            print("Билеты на этот фильм закончились.")
            continue
        
        try:
            tickets = int(input(f"Сколько билетов на '{movie}' Вы хотите купить? "))
        except ValueError:
            print("Пожалуйста, введите число.")
            continue
        
        if tickets <= 0:
            print("Количество билетов должно быть положительным.")
            continue

        if tickets > cinema[movie]["места"]:
            print("Недостаточно билетов.")
            continue
        else:
          print("Корзина пуста.")

    print(f"Общая стоимость: {movie} сом")
    if tickets:
        print(f"(Скидка 20%: {int(tickets)} сом)")

    print("\nОстаток мест:")
    for city, info in tickets.input():
        print(f"{city}: {info['места']} мест")
        
        
        # Уменьшаем количество мест и добавляем в корзину
        cinema[movie]["места"] -= tickets
        basket.append((movie, tickets))
        total_price += cinema[movie]["цена"] * tickets

    # Применяем скидку, если сумма превышает 1000 сом
    if total_price > 1000:
        total_price *= 0.9  # 10% скидка
        total_price % 20
        
    # Выводим результаты
    print("\nСписок купленных билетов:")
    for movie, count in basket:
        print(f"{movie}: {count} билет(ов)")
    
    print(f"Итоговая сумма: {total_price:.2f} сом")

# Пример использования функции
cinema = {
    "Аватар": {"цена": 400, "места": 5},
    "Дюна": {"цена": 350, "места": 3},
    "Шрек": {"цена": 200, "места": 10},
    "Чебурашка": {"цена": 250, "места": 4}
    
}

cinema_booking(cinema)


