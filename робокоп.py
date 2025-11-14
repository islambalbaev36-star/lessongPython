
def car_rental(cars, services):
    orders = []
    total_sum = 0

    name = input("Введите Ваше имя: ")
    passengers = int(input("Введите количество пассажиров: "))

    while True:
        car_category = input("Введите категорию машины (Эконом, Комфорт, Бизнес, Внедорожник) или 'стоп' для завершения: ").strip().lower()
        
        if car_category == 'стоп':
            break

        # Приводим категорию к правильному регистру
        car_category = car_category.capitalize()

        if car_category not in cars:
            print("Такой категории нет. Пожалуйста, выберите другую категорию.")
            continue

        car_info = cars[car_category]

        if car_info["машины"] <= 0:
            print("Нет свободных машин в этой категории.")
            continue

        if passengers > car_info["макс_пассажиров"]:
            print("В этой машине недостаточно мест для Ваших пассажиров.")
            continue

        days = int(input("Введите количество дней аренды: "))
        
        # Спросим про дополнительные услуги
        selected_services = input("Введите дополнительные услуги через запятую (или оставьте пустым): ").strip().lower()
        selected_services = [service.strip().capitalize() for service in selected_services.split(",") if service.strip()]

        # Рассчитаем стоимость
        service_cost = sum(services[service] for service in selected_services if service in services)
        rental_cost = (car_info["цена"] + service_cost) * days

        # Сохраняем заказ
        orders.append({
            "машина": car_category,
            "дни": days,
            "услуги": selected_services,
            "цена": rental_cost
        })

        total_sum += rental_cost
        
        # Уменьшаем количество машин
        cars[car_category]["машины"] -= 1

    # Применяем скидки
    discount = 0
    if total_sum > 25000:
        discount = total_sum * 0.10
    elif total_sum > 10000:
        discount = total_sum * 0.15

    total_sum -= discount

    # Выводим результаты
    print("\nСписок арендованных машин:")
    for order in orders:
        print(f"Машина: {order['машина']}, Дни: {order['дни']}, Услуги: {', '.join(order['услуги'])}, Цена: {order['цена']} сом")

    print(f"\nИтоговая сумма: {total_sum} сом (скидка: {discount} сом)")
    
    print("\nОстаток машин по категориям:")
    for category, info in cars.items():
        print(f"{category}: {info['машины']} свободных")

# Пример использования
cars = {
    "Эконом": {"цена": 2000, "машины": 5, "макс_пассажиров": 4},
    "Комфорт": {"цена": 3500, "машины": 3, "макс_пассажиров": 5},
    "Бизнес": {"цена": 6000, "машины": 2, "макс_пассажиров": 5},
    "Внедорожник": {"цена": 8000, "машины": 2, "макс_пассажиров": 7}
}

services = {
    "Детское кресло": 500,
    "GPS-навигация": 700,
    "Страховка": 1500
}

car_rental(cars, services)