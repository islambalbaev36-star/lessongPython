def car_rental(cars, services):
    orders = []
    
    # Запрашиваем имя и количество пассажиров
    name = input("Введите Ваше имя: ")
    passengers = int(input("Введите количество пассажиров: "))
    
    while True:
        car_category = input("Введите категорию машины (Эконом, Комфорт, Бизнес, Внедорожник) или 'стоп' для завершения: ").strip().lower()
        
        if car_category == 'стоп':
            break
        
        # Приводим к правильному регистру для поиска
        car_category = car_category.capitalize()
        
        # Проверяем, есть ли такая категория
        if car_category not in cars:
            print("Такой категории нет. Попробуйте еще раз.")
            continue
        
        # Проверяем наличие свободных машин и вместимость
        if cars[car_category]["машины"] <= 0:
            print("Нет свободных машин в этой категории.")
            continue
        
        if passengers > cars[car_category]["макс_пассажиров"]:
            print("Слишком много пассажиров для этой машины.")
            continue
        
        # Спрашиваем количество дней аренды
        days = int(input("Введите количество дней аренды: "))
        
        # Спрашиваем про дополнительные услуги по отдельности
        selected_services = []
        total_service_cost = 0
        
        while True:
            service = input("Введите дополнительную услугу (Детское кресло, GPS-навигация, Страховка) или 'стоп' для завершения: ").strip()
            
            if service.lower() == 'стоп':
                break
            
            if service in services:
                selected_services.append(service)
                total_service_cost += services[service]
            else:
                print(f"Услуга '{service}' недоступна.")
                # Проверяем наличие свободных машин и вместимость
        if cars[car_category]["машины"] <= 0:
            print("Нет свободных машин в этой категории.")
            continue
        # Рассчитываем стоимость
        car_price = cars[car_category]["цена"] * days
        total_cost = car_price + total_service_cost
        
        # Сохраняем заказ
        orders.append({
            "машина": car_category,
            "дни": days,
            "услуги": selected_services,
            "цена": total_cost
        })
        
        # Уменьшаем количество доступных машин
        cars[car_category]["машины"] -= 1
        
        print(f"Машина {car_category} успешно арендована на {days} дней.")
    
    # Подсчет итоговой суммы и применение скидки
    total_amount = sum(order["цена"] for order in orders)
    if total_amount > 20000:
        total_amount *= 0.9 # Применяем 10% скидку
        print(f"Начальная цена: {total_cost} сом.")
    print(f"Процент скидки: {'*= 0.9'}%")
    print(f"Сумма скидки: {'*= 0.9'} сом.")
    print(f"Итоговая цена со скидкой: {cars, services} сом.")
    # Выводим результаты
    print("\nСписок арендованных машин:")
    for order in orders:
        print(f"Машина: {order['машина']}, Дни: {order['дни']}, Услуги: {', '.join(order['услуги'])}, Цена: {order['цена']} сом")
    
    print(f"\nИтоговая сумма: {total_amount:.2f} сом")
    
    print("\nОстаток машин по категориям:")
    for category, info in cars.items():
        print(f"{category}: {info['машины']} машин(ы)")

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

car_rental(cars, services)
