#В каве есть спи сок заказов клиентов.
#Каждый заказ - это название блюда (строка).
#Нужно написать программу, которая:
orders=["Кофе","Чай","Пирок","Капучино","Салат","Краб"]
print("""
1.Показфвать все заказы 
2.Считает ,скольео заказов начинается с опредилёной буквы      
3.Проверяет ,поиск заказа с опредилёным словом (например,"кофе")
4.Добовляет новый заказ ,если он написан буквами,а не цифрами""")
choice = int(input("Выберите действие:"))
if choice == 1:
    print("Список заказов:")
    for order in orders:
        print("-", order)
elif choice == 2:
    letter = input("Введите букву: ").capitalize()
    count = sum(1 for  o in orders if o.startswith(letter))
    print(f"Количество заказов, начинающихся на '{letter}': {count}")
elif choice == 3:
    word = input("Введите слово для поиска: ").lower()
    found = [o for o in orders if word in o.lower()]
    if found:
        print("Найденные заказы:", ", ".join(found))
    else:
        print("Заказ не найден.")
elif choice == 4:
    new_order = input("Введите новый заказ: ")
    if new_order.isalpha():
        orders.append(new_order.capitalize())
        print("Заказ добавлен!")
        print("Обновлённый список заказов:", orders)
    else:
        print("Ошибка: название заказа должно содержать только буквы!")
else:
    print("Неверный выбор. Попробуйте снова.")      