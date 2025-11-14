# Циклы
for num in range(0,101,2):
   print(num,'hello')
 
numbers = []
for num in range(1,101,2):
    numbers.append(num)
print(numbers)

name = 'Islam2006blaga'
nums = []
for n in name:
    if n.isdigit():
       nums.append(n)
print(nums)

Lista = ['Gena','Aibek','Mili'] 
lst = []
for l in Lista:
    lst.append(lupper())
print(lst)
 
# float
# str
# int
# bool
# list [] изменяемый тип даных
# tuple () незменяемый тип данных
# set - множества - {34,46,557}
# dict - dictionary - словари {key:value}
names = {
    'Elnura':17,
     'Davlet':24,
      'Gena':34,
}
for n, v in names.items():
   print(n, v+1)

# у нас есть список телефонных номеров, нам надо создать программу которая будет спрашивать действие:
# 1-добавить новый номер телефона
# 2-удалить номер телефона
# 3 -поиск имени и вывод имени и телефона
# 4 - изменение имени и телефона 
contact_names ={
    'Davlet':996770700700,
    'Aliya':9962022456456,
    'Adilet':996550343434,
}

