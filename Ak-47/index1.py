# # Напиши програму <<Журнал класса>>.
# # В журнале хранятся ученики,их придметы и оценки.
# # Пользователь может:
# usl = """
# 1.Показать всех учеников.
# 2.Добавить ученика.
# 3.Добавить предмет ученику.
# 4.Добавить оценку по предмет ученику.
# 5.Показать все придметы и оценки учиника.
# 6.Посчитать средние оценки учиника.
# 7.посчитай общию среднию ойенку по всему классу.
# 8.Выйти."""
# students = {
#     "Алия": {
#       "Матиматика": [5,4],
#       "История": [4,4]
#     },
#     "Малика": {
#       "Физика": [4,5],
#       "Литература": [5]
#     }
# }
# while True: 
#     print(usl) 
#     req = input('Выберите действие')
#     if req == '1':
#      for name, predmets in students.items():
#          print(name)
#          for pred, bal in predmets.items():
#             print(f'    {pred}: {bal}')
#     elif req=='2':
#         name = input("Добавить ученика: ")
#         if name in students:
#             print("Такой студент уже есть")
#         elif name not in students:
#             students[name]={}
#             print("успех")
#     elif req =='3':
#            name = input("К какому ученику: ") 
#            if name in students:
#               predmet = input("Выберите предмет: ") 
#               students[name][predmet] = []
#               print("Успех")
#            else:
#                print("нет такого студента")
#     elif req =='4':
#           name = input("К какому ученику: ")
#           if name in students:
#              predmet = input("Выберите предмет: ")
#           if predmet in students[name]:
#              ball = int(input("Сколько ставим: "))
#              students[name][predmet].append(ball)
#              print("Успех")
#           else:
#               print("Нет такого предмета")



# # Напишите программу<<Барбершоп>>
# # В барбершопе можно:
Usl ="""
# #1.Показать список барберов и их услуги.
# #2.Записаться на услугу к выбрану барберу.
# #3.Отменить запись по имени клиента.
# #4.Показать все записи.
# #5.Найти самого популярного барбера (у каго больше всего клиентов).
# #6.Выйти."""
barbers ={
     "Алия":{
          "Стрижка":500,
          "Бритье":300

          },
          "Давлет":{"Стрижка":450,"Осветление":800},
          "Ахмед":{"Модная Стрижка":700,"Укладка":400}
 }
while True:
  print(Usl)  
  numreq = input('Выберите действие:')
  if numreq == "1": 
        for name,service in barbers.items():
            print(name)
            for sub,price in service.items():
                print(f'  {sub}:{price}сом')
  elif numreq =='2':
      sign_up = input('Записатьса к барберу:')
      author = input('ведите барбера:')