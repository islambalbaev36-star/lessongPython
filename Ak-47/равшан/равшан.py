# Новые темы:
#Работа с файлами
#Тернарный оператор
#Генератор списков
#1111
# Новая тема: Работа с файлами
# mode режим:
#r- read -чтение 
#w - write - писать - создание нового файла , старый очишает
# a - appendn - добавлять, без удаления старого 
#x создание нового файла, но если есть такая то вызов ошибка
# b -binary - используется вместе с гв и wb
#t текстовый режим по умолчанию
# open() функция во круг которого все крутится
with open('pcs.txt','w',encoding='utf - 8')as file:
    file.write('ПКС-01 постояна приходят вовремя\n')
    file.write('за последуйшие опаздание свыше 5 минут,без обьеснительногозаходить нельзя будет')
####
#with open('pcs.txt','r',encoding='utf - 8')as file:
#    content = file.read()
#    print(content)
while True:
    login = input ("Введите логин:").strip()
    if login == "стоп":
        break
    password =input("введите пароль:")
    if len(password)<6:
        print("Пароль дольжен быть больше 6 символов")
        continue
    with open('users.txt','a',encoding='utf-8')as file:
        file.write(f"{login}пароль:{password}\n")
# Тернарный оператор 
# 11111                   
age = 20
if age >=18:
    status = "Взрослый"
else:
    status = "Несовершеннолетний"
print(status)
#####
status2 = "Взрослый"if age >= 18 else "несовршеннлнтний"
print(status2)
######
n = 5
if n >= 0:
     print("positive")
else:
    ("negative") 
####тернарный
print("positive" if  n>=0 else "negative")  
####
def ball_to_mark(ball):
    return 'отлично' if ball >=90 else 'xopoшo' if ball >=75 else 'yдов' if ball >= 65 else'неудов'
print(ball_to_mark(76))
####
temperature = -5
print(f"На улице {'тепло' if temperature >0 else 'холодно'}")
####
nums = []
for i in range(100):
    nums.append(i)
print(nums)
####
numbers =[i for i in range(100)]
print(numbers)
####
nubers = [i for i in range(100) if i %2==0]
print(numbers)      

                   
