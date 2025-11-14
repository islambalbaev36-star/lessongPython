is_fast = True
if is_fast:
    car ="Ferrari"
else:
    car = "Tico"
print (car)
##### Тернаный оператор
print('Ferrari2' if is_fast else 'tico2')
####
a,b,c = 4, 5, 1 # множиственое присвоение
print(a if a>b and a>c else b if c>b else c )        
#
data = []
for i in range (100):
    if i % 2 == 0:
        data.append(i)
print(data)
# Генератор списка
