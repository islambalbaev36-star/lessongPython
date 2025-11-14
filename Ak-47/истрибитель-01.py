def hotel_booking(hotel):
    booking = [] # список тех кто забронил
    total = 0 # общая сумма будет в нем
    name = input("Имя: ")
    guests = int(input("количество гостей: "))
    while True:
        room = input("У нас есть\nСтандарт, Комфорт и Люкс\на какой? ").capitalize()
        if room == "Стоп":
            print("Спасибо что зашли")
            break
        if room not in hotel:
            print("Такого номера нет, есть только: Стандарт, Комфорт и Люкс")
            continue
        if hotel[room]["места"] == 0:
            print(f"Номеров {room} больше нет")
            continue
        if guests > hotel[room]["макс_гостей"]:
            print("Слишком много гостей для этого номера")
            continue
        nights = int(input("Сколько ночей? "))
        if nights <= 0:
            print("Должно быть минимум 1 ночь или выше")
            continue
        sums = hotel[room]["цена"] * nights
        total = total + sums 
        hotel[room]["места"] -= 1
        booking.append(f"{room} {nights} = {sums}")
        print(f"Вы {name} забронили {room} на {nights} ночей за {sums}")
        print(total, 'total')
    
    if total > 20000:
        dis = total * 0.15
        total = total - dis
        print(f"Итоговая сумма: {total} сом (со скидкой 15%) ")
    else:
        print(f"Итоговая сумма: {total} сом ")

hotelList = {
    "Стандарт": {"цена": 3000, "места": 5, "макс_гостей": 2},
    "Комфорт": {"цена": 5000, "места": 3, "макс_гостей": 3},
    "Люкс": {"цена": 10000, "места": 2, "макс_гостей": 4}
}
hotel_booking(hotelList)










