# Напиши програму <<Журнал класса>>.
# В журнале хранятся ученики,их придметы и оценки.
# Пользователь может:
usl = """
1.Показать всех учеников.
2.Добавить ученика.
3.Добавить предмет ученику.
4.Добавить оценку по предмет ученику.
5.Показать все придметы и оценки учиника.
6.Посчитать средние ойенки учиника.
7.посчитай общию среднию ойенку по всему классу.
8.Выйти."""
students = {
    "Иванов":{
    "Матиматика":[5,4],
    "История":[4,4],
    },
    "Петров":{
    "Физика":[4,5],
    "Литература":[5],
    }
}
while True: 
    print(usl) 
    req = input('Выберите действие')
    if req == '1':
      for student,pr in students.items():
         print(students)
         for g,b in pr.items():
            print(f'{g}:{b}')
    elif req=='2':
        name = input("Ведите фамилию студент ")
        if name not in students:
            students[name]={}
        print( students)
    elif req =='3':
        if name in student:
           name = input("Ведите фамилию студент ") 
           if req in student [name]:
              predmet =input("Какой предмет предмет студенту?") 
              if predmet in students[name]:
                 print("предмет уже есть")
        else:
              students[name][predmet]=[]
              print("предмет добавлен")
    elif req =='4':
       name = input("Ведите фамилию студент ")
       if name in students:
          predmet=input("какой предмет студенту?")
          if predmet in students[name]:
             ball=input("Какой оценка предмету?")
             students[name][predmet].append(int(ball))
             print("Добавлено")
    elif req =='5':
       if name in student:()
          
                   
