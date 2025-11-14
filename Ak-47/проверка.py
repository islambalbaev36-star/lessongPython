#dictl ={"name":"Mike","salary":8000}
#temp = dictl.pop("age")
#print(temp)

#a = []
#a+= "Python"
#b = ["Python"]
#if a == b :
 #   print(True)
#else:
 #   print(False)

#a = [0,2,-4,-2,1]
#for i in a:
 #   if i <0:
  #      a.append(abs(i))
   #     x=i
    #    print(x)
# Функции
# 1 встроенные функции
# print() input() int() float() bool() str() set() list() dict() tuple() len() type()
#2 пользовательские функции то что мы напишем через def вызывать и использовать сколько угодно. # Функция это кусочек кода который мы можем один раз написать, а потом
# Она помогает:
# 1) не повторять один и тот же код
# 2) удобно передавать данные внутрь и получать результат
# 3) делает программу аккуратнее и понятнее
# def - используется только когда создаем функцию, а вызов функции делает через имя функции и круглые скобки ()   

# фунуция оргументом
def HelloPrint2(name):# обьевление функции
    print("hello world",name)

HelloPrint2('Aliya')

def calc_pol(a,b):
    print(a+b)

    calc_pol(4,6)
def calc_pol2(a,b):    
    return a+b
print(calc_pol2(7,9))
def HelloBro():
    name = input("Ваше имя:")
    print("Добро пажаловать в базу ,наш любимый(ая)",name)

# калькулятр
def calculator():
    while True:
        try:
            a = int(input('первое число:'))
        except ValueError:
            print("пишите только числа")
            continue
        simbol = input('символ:')
        try:
            b=int(input('второе число:'))
        except ValueError:
            print("Пишите тольеко числа")
            continue
        if simbol =='+':
            print(a+b)
        elif simbol == '_':
            print(a-b)
        elif simbol == '*':
            print