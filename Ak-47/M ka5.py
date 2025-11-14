# Напишите рограмму<<Барбершоп>>
# В барбершопе можно:
Usl ="""
#1.Показать список барберов и их услуги.
#2.Записаться на услугу к выбрану барберу.
#3.Отменить запись по имени клиента.
#4.Показать все записи.
#5.Найти самого популярного барбера (у каго больше всего клиентов).
#6.Выйти."""
barbers ={
    "Алия":{"Стрижка":500,"Бритье":300},
    "Давлет":{"Стрижка":450,"Осветление":800},
    "Ахмед":{"Модная Стрижка":700,"Укладка":400}
}
record = []
while True:
  print("\nМеню:\n1 - Показать список барберов и их услуги\n2 - Записаться на услугу\n3 - Отменить запись по имени клиента\n4 - Показать все записи\n5 - Найти самого популярного барбера\n6 - Выйти")
  choice = input("Выберите действие: ")
  if numreq == "1": 
        for name,service in barbers.items():
            print(name)
            for sub,price in service.items():
                print(f'  {sub}:{price}сом')
  if numreq == "2":
        name = input("Введите имя клиента: ")
        barber = input("Выберите барбера: ")
        if barber in barbers:
            print("Доступные услуги:")
            for service in barbers[barber]:
                print(service)
            service = input("Выберите услугу: ")
            if service in barbers[barber]:
                numreq=input({"client": name, "barber": barber, "service": service})
                print("Запись добавлена.")
            else:
                print("Нет такой услуги у выбранного барбера.")
        else:
            print("Нет такого барбера.")
  if numreq == "3":
            name = input("Введите имя клиента для отмены записи: ")
            before = len(function)
            function[:] = [app for app in function if app["client"] != name]
            if len(function) < before:
                print("Запись отменена.")
            else:
                print("Запись не найдена.")
  if numreq == "4":
            if function:
                for app in function:
                    print(f"{app['client']} записан к {app['barber']} на {app['service']}")
            else:
                print("Нет записей.")
  if numreq == "5":
            counts = {}
            for app in function:
                barber = app["barber"]
                counts[barber] = counts.get(barber, 0) + 1
            if counts:
                popular = max(counts, key=counts.get)
                print(f"Самый популярный барбер: {popular} ({counts[popular]} клиентов)")
            else:
                print("Нет записей.")
  if numreq == "6":
            print("Выход из программы.")
            break
  
  else:
        print("Некорректный выбор.")
      

      
            


