#Фитнес-центр предлагает разные абонементы (месячные, годовые, по занятиям) .
# Каждый тариф имеет:цену, количество доступных мест, уровень сложности (начальный / средний / продвинутый), количество тренировок в месяц.
# Клиент может:
#1. Зарегистрироваться с именем и своим уровнем подготовки.
#2. Выбирать один или несколько абонементов.
#3. Добавлять дополнительные услуги (личный тренер, питание, бассейн).
#4. Получать скидку 15%, если сумма > 120 000 сом.
#5.Получать бонусные баллы (5% от суммы), которые можно потратить на оплату след. заказа.
#6.Система должна вести историю заказов и остаток мест.
#7. Проверять, подходит ли абонемент по уровню.
def fitnes_center(plans,services,clients):
    total=0
    orders=[]
    name=input("ваше имя:").title().strip()
    if name in clients:
        print(f"С возврашением,{name}")
        level = clients[name]['уровень']
        point=clients[name]['баллы']
    else:
        print("Добро пожаловать витнис зал")
        level=input("Ваш уровень для тринероваак [Начальный/средний /продвинутый]:")
        clients[name]={"уровень":level,"баллы":0,"история":[]}
        points=0#баал
    level_rank={'Начальнывй':1,'средный':2,'продвинутый':3}
    if level not in level_rank:
        print("Ошибка:неверный уровень")
        return
    while True:
        print("Доступные абонименты:")
        for plan,info in plans.items():
            print(plan,info)
        choice=input("Выберите абонимент (или' стоп' )").title().strip()
        if choice=='стоп':
            break
        if choice not in plans:
            print("Такого абонета нет.")
            continue
        if plans[choice]["места"]==0:
            print("Мест не осталось")
            continue
        if level_rank[level]<level_rank[plans[choice]['уровень']]:
            print("Ваш уровень  недостаточен для этого абонимента")
            continue
        try:
            count = int (input("Количество абониментов вы хотите?"))
        except ValueError:
            print("Пишите только числа")
            continue
        if count <=0:
            print("Числа должны быть выше нуля")
            continue
        if count>plans[choice]["места"]:
            print("Не достатолчна мест,у нас на этот тариф :",plans[choice]["Места"])
            continue
        #доп услуги 
        choice_service=input(
            f"Доп.услуги :{','.join(services.keys())}или 'нет': "
        ).split(',')

plans = { 'Месячный': {'цена': 10000, 'места': 10, 'уровень': 'начальный', 'тренировки': 12},
    'полугодовой': {'цена': 45000, 'места': 5, 'уровень': 'средний', 'тренировки': 72},
    'годовой': {'цена': 80000, 'места': 3, 'уровень': 'продвинутый', 'тренировки': 150},
}
services ={
    'тренер': 5000,
    'питание': 3000,
    'бассейн': 4000,
}
clients = {}#здесь будет база клиентов зала
fitnes_center(plans, services,clients)
summa = float(input("Ведите суму покупки (в сомах):"))
if summa > 120000:
    skidka = summa*0.15
    itog = summa - skidka
    print (f"Вам педставлена скидка 15%({skidka:.2f}сом).")
    print (f"Итоговая  сума к оплате :{itog:.2f}сом.")
else:
    print(f"Скидка не принемается.Сума к оплате :{summa:.2f}сом. ")
    summa = float(input("Введите сумму покупки (в сомах): "))
####
# Проверяем условие для скидки
if summa > 120000:
    skidka = summa * 0.15
    itog = summa - skidka
    print(f" Вам предоставлена скидка 15% ({skidka:.2f} сом).")
else:
    skidka = 0
    itog = summa
    print(" Скидка не применяется.")

# Начисляем бонусные баллы 5% от итоговой суммы
bonus = itog * 0.05

print(f"💰 Итоговая сумма к оплате: {itog:.2f} сом.")
print(f"🎁 Вам начислено бонусов: {bonus:.2f} баллов, их можно использовать при следующей оплате.")
import json, os
from datetime import datetime
####
F = "store_data.json"
TH = 120000.0
DR = 0.15
BR = 0.05

def load():
    if os.path.exists(F):
        return json.load(open(F, encoding="utf-8"))
    return {
        "products": {"1": {"name":"Товар A","price":50000,"stock":5},
                     "2": {"name":"Товар B","price":30000,"stock":3}},
        "customers": {}, "orders": [], "next_id":1
    }

def save(d): json.dump(d, open(F,"w",encoding="utf-8"), ensure_ascii=False, indent=2)

def show_products(d):
    print("\nID  Название        Цена     Остаток")
    for pid,p in d["products"].items():
        print(f"{pid:2}  {p['name'][:12]:12} {p['price']:8.0f} {p['stock']:8}")

def place_order(d):
    cust = input("Имя клиента: ").strip() or "Гость"
    d["customers"].setdefault(cust, {"bonus":0.0})
    cart = {}
    while True:
        show_products(d)
        pid = input("ID товара (Enter — готово): ").strip()
        if not pid: break
        if pid not in d["products"]:
            print("Неверный ID"); continue
        q = int(input("Количество: "))
        if q <= 0 or q > d["products"][pid]["stock"]:
            print("Недоступно"); continue
        cart[pid] = cart.get(pid,0)+q
        print("Добавлено.")
    if not cart:
        print("Корзина пуста."); return

    subtotal = sum(d["products"][pid]["price"]*q for pid,q in cart.items())
    discount = subtotal*DR if subtotal>TH else 0.0
    total = subtotal - discount

    # использование бонусов
    avail = d["customers"][cust]["bonus"]
    use = 0.0
    if avail>0:
        ans = input(f"Бонусов {avail:.2f}. Использовать? (y/N): ").lower()
        if ans=="y":
            use = min(avail, total)
            total -= use
            d["customers"][cust]["bonus"] -= use

    # начисление бонусов
    earned = total * BR
    d["customers"][cust]["bonus"] += earned

    # уменьшить остатки и записать заказ
    for pid,q in cart.items():
        d["products"][pid]["stock"] -= q

    order = {
        "id": d["next_id"], "time": datetime.utcnow().isoformat()+"Z",
        "customer": cust, "items":[{"id":pid,"qty":q} for pid,q in cart.items()],
        "subtotal":subtotal, "discount":discount, "bonus_used":use,
        "paid": total, "bonus_earned":earned
    }
    d["orders"].append(order); d["next_id"]+=1; save(d)

    print(f"\nЗаказ #{order['id']} оформлен. К оплате: {total:.2f}. Начислено бонусов: {earned:.2f}.")

def show_orders(d):
    if not d["orders"]: print("Нет заказов."); return
    for o in d["orders"][-10:]:
        print(f"#{o['id']} {o['time']} {o['customer']} — оплатили {o['paid']:.2f}")

def menu():
    d = load()
    while True:
        print("\n1.Показать товары  2.Сделать заказ  3.История  0.Выход")
        c = input("Выбор: ").strip()
        if c=="1": show_products(d)
        elif c=="2": place_order(d)
        elif c=="3": show_orders(d)
        elif c=="0": save(d); print("Выход."); break
        else: print("Неверно.")

if __name__=="__main__":
    menu()        
import json, os
from datetime import datetime

F = "store_data.json"
TH = 120000.0
DR = 0.15
BR = 0.05

LEVEL_SILVER = 100000.0
LEVEL_GOLD = 500000.0

def load():
    if os.path.exists(F):
        return json.load(open(F, encoding="utf-8"))
    return {
        "products": {"1": {"name":"Товар A","price":50000,"stock":5},
                     "2": {"name":"Товар B","price":30000,"stock":3}},
        "customers": {}, "orders": [], "next_id":1
    }

def save(d): json.dump(d, open(F,"w",encoding="utf-8"), ensure_ascii=False, indent=2)

def show_products(d):
    print("\nID  Название        Цена     Остаток")
    for pid,p in d["products"].items():
        print(f"{pid:2}  {p['name'][:12]:12} {p['price']:8.0f} {p['stock']:8}")

def place_order(d):
    cust = input("Имя клиента: ").strip() or "Гость"
    d["customers"].setdefault(cust, {"bonus":0.0})
    cart = {}
    while True:
        show_products(d)
        pid = input("ID товара (Enter — готово): ").strip()
        if not pid: break
        if pid not in d["products"]:
            print("Неверный ID"); continue
        q = int(input("Количество: "))
        if q <= 0 or q > d["products"][pid]["stock"]:
            print("Недоступно"); continue
        cart[pid] = cart.get(pid,0)+q
        print("Добавлено.")
    if not cart:
        print("Корзина пуста."); return

    subtotal = sum(d["products"][pid]["price"]*q for pid,q in cart.items())
    discount = subtotal*DR if subtotal>TH else 0.0
    total = subtotal - discount

    avail = d["customers"][cust]["bonus"]
    use = 0.0
    if avail>0:
        ans = input(f"Бонусов {avail:.2f}. Использовать? (y/N): ").lower()
        if ans=="y":
            use = min(avail, total)
            total -= use
            d["customers"][cust]["bonus"] -= use

    earned = total * BR
    d["customers"][cust]["bonus"] += earned

    for pid,q in cart.items():
        d["products"][pid]["stock"] -= q

    order = {
        "id": d["next_id"], "time": datetime.utcnow().isoformat()+"Z",
        "customer": cust, "items":[{"id":pid,"qty":q} for pid,q in cart.items()],
        "subtotal":subtotal, "discount":discount, "bonus_used":use,
        "paid": total, "bonus_earned":earned
    }
    d["orders"].append(order); d["next_id"]+=1; save(d)

    print(f"\nЗаказ #{order['id']} оформлен. К оплате: {total:.2f}. Начислено бонусов: {earned:.2f}.")

def show_orders(d):
    if not d["orders"]: print("Нет заказов."); return
    for o in d["orders"][-10:]:
        print(f"#{o['id']} {o['time']} {o['customer']} — оплатили {o['paid']:.2f}")

def check_subscriber_level(d):
    name = input("Имя абонента для проверки: ").strip()
    if name == "":
        print("Имя не введено."); return
    # общая потраченная сумма по истории (по полю subtotal)
    total_spent = sum(o.get("subtotal", 0.0) for o in d["orders"] if o.get("customer") == name)
    bonus = d.get("customers", {}).get(name, {}).get("bonus", 0.0)

    if total_spent >= LEVEL_GOLD:
        level = "Gold"
        suitable = True
    elif total_spent >= LEVEL_SILVER:
        level = "Silver"
        suitable = True
    else:
        level = "Bronze"
        suitable = False

    print(f"\nАбонент: {name}")
    print(f"Уровень: {level}")
    print(f"Суммарно потрачено: {total_spent:.2f} сом")
    print(f"Текущие бонусы: {bonus:.2f} сом")
    print("Подходит по уровню:" , "Да " if suitable else "Нет ")
    # при желании можно вернуть значения
    return {"name": name, "level": level, "total_spent": total_spent, "bonus": bonus, "suitable": suitable}

def menu():
    d = load()
    while True:
        print("\n1.Показать товары  2.Сделать заказ  3.История  4.Проверить уровень абонента  0.Выход")
        c = input("Выбор: ").strip()
        if c=="1": show_products(d)
        elif c=="2": place_order(d)
        elif c=="3": show_orders(d)
        elif c=="4": check_subscriber_level(d)
        elif c=="0": save(d); print("Выход."); break
        else: print("Неверно.")
if __name__=="__main__":
    menu()  
                



