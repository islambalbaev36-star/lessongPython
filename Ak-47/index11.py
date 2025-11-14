# def sum2(a,b):
#     print(a+b)
# sum2(5,6)
# #короткая и легкая версия при помаши *args - arguments оно обликчает нам работу можно сказать что она нам распакует
# def sum2(*args):
#     total = 0
#     for i in args:
#         total+=i
#     print(f"Сумма: {total}")
# sum2(5,6,5,6,78)
# ####
# a = [1,2,3,4]
# b = [*a,5,6,7,8,9]
# print(b)
# #####
# def printPoint(student, *args):
#     print(f"{student}")
#     for i in args:
#         print("Балл: ", i)

# printPoint('Bayel', 40,50)
# # **kwargs - keyword arguments - dict {}
# def show(**kwargs):
#     for k,v in kwargs.items():
#         print(f"{k}:{v}")
# show(name='Gena', age=45, city='Bishkek', gender='Male')
# ####
# def pets(owner, **kwargs):
#     print(f"Владелец:{owner}")
#     for k,v in kwargs.items():
#         print(k,v)
# pets('Davlet', dog='Bobik', cat="Lol", eats=['fish', 'meat'])
# ######
my_str = 'wegf6grgr56egfreg576'
nums = []# внутри должны лежать только числа
temp = ""
for i in my_str:
    if i.isdigit():
        temp += i
    else:
        if temp:
            nums.append(int(temp))
            temp = ""
if temp:  # если строка заканчивалась числом
    nums.append(int(temp))
    print(nums)
#####

import re
my_str = 'wegf6grgr56egfreg576'
nums = re.findall('[0-9]+', my_str)   # ищем последовательности цифр
numbers = []
for i in nums:
    numbers.append(int(i))
print(numbers)  # [6, 56, 576]
#####
my_str = 'wegf6grgr56egfreg576'
nums = [int(i) for i in my_str if i.isdigit()]
print(nums)  # [6, 5, 6, 5, 7, 6]


























