#Тема:Исключение - try except
try:
    a = int(input("Ведите число:"))
except ValueError:
    print("Так делать нельзя,только число")

try:
    print(10/2)
except ZeroDivisionError:
    print('на ноль делить нельзя')

try:
    print(5+"hello")
except TypeError:
    print("Типы даных разные")
#1)Есть словарь с возрастами.Если ученик не найден-обработать ошибку.
ages = {"Алиса":15,"Бек":16,"Айдана":14}


#2)У нас есть список чисел. Пользователь вводит индекс.Если индекс неверный- обработать ошибку.
#           0  1  2  3  4  5  
numbers = [10,20,30,40,50,60,]
try:
    index = int(input("Введите индекс числа: "))
    print(f"Число по индексу {index}: {numbers[index]}")
except IndexError:
    print("Индекс вне диапазона.")
except ValueError:
    print("Ошибка: неверное значение для преобразования в int!")
# добавить програму
while True:
    num1 = int(input("первое:"))
    simbol = input("символ + - * / ** // % ")
    num2 = int(input("второе:"))
    if simbol == '+':
        print(num1+num2)

        