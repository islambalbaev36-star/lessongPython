# ЗАДАЧА: «Система управления рестораном»
# Требуется разработать систему моделирования работы ресторана, используя инкапсуляцию, наследование, полиморфизм, а также *args и **kwargs.

# Класс Ingredient:
# защищённые атрибуты: _name, _quantity (в граммах)
# приватный атрибут: __price_per_gram
# свойство price_per_gram (цена ≥ 0.1)
# метод cost(weight): возвращает стоимость weight граммов

# Класс Dish (базовый класс для всех блюд):
# защищённые атрибуты: _name, _ingredients (словарь: ингредиент → граммы)
# приватный атрибут: __base_price (минимум 20 сом, через свойство)
# метод total_cost(): стоимость ингредиентов + base_price
# метод info(): будет переопределён в наследниках

# Наследники Dish:
# • HotDish — горячее блюдо
# Доп. атрибут: _spicy_level (0–5)
# info(): «Горячее блюдо: <name>, острота <spicy>, цена <total_cost>»
# • Dessert — десерт
# Доп. атрибут: _sweetness (0–10)
# info(): «Десерт: <name>, сладость <sweetness>, цена <total_cost>»
# • Drink — напиток
# Доп. атрибут: _volume_ml
# info(): «Напиток: <name>, объем <volume> мл, цена <total_cost>»

# Класс Kitchen:
# защищённый список _dishes
# метод add_dishes(*dishes): принимает любое количество блюд
# метод find_dishes(**filters): поиск по любым параметрам (name, spicy_level, sweetness и т.д.)
# метод remove_dish(dish)
# метод all_dishes(): возврат копии списка

# Класс Restaurant:
# атрибут name
# объект kitchen
# приватный атрибут __income (через свойство только чтение)
# метод order_dish(dish_name): продаёт блюдо, увеличивает доход, убирает из меню
# метод menu(): список всех блюд через info()
# метод status(): доход и количество оставшихся блюд 
class Ingredient:
    def __init__(self, name, quantity, price_per_gram):
        self._name = name
        self._quantity = quantity
        self.__price_per_gram = price_per_gram
    @property
    def price_per_gram(self):
        return self.__price_per_gram
    
    @price_per_gram.setter
    def price_per_gram(self, value):
        if value >= 0.1:
            self.__price_per_gram = value

    def cost(self, weight):
        return weight * self.__price_per_gram


class Dish:
    def __init__(self, name, ingredients, base_price):
        self._name = name
        self._ingredients = ingredients  # dict {Ingredient: grams}
        self.__base_price = base_price
    @property
    def base_price(self):
        return self.__base_price
    @base_price.setter
    def base_price(self, value):
        if value >= 20:
            self.__base_price = value
    def total_cost(self):
        total = self.__base_price   
        for ing, grams in self._ingredients.items():
            total += ing.cost(grams)
        return total
    def info(self):
        return f"Блюдо: {self._name}, цена {self.total_cost()} сом"
class HotDish(Dish):
    def __init__(self, name, ingredients, base_price, spicy_level):
        super().__init__(name, ingredients, base_price)
        self._spicy_level = spicy_level
    def info(self):
        return f"Горячее блюдо: {self._name}, острота {self._spicy_level}, цена {self.total_cost()} сом"
class Dessert(Dish):
    def __init__(self, name, ingredients, base_price, sweetness):
        super().__init__(name, ingredients, base_price)
        self._sweetness = sweetness
    def info(self):
        return f"Десерт: {self._name}, сладость {self._sweetness}, цена {self.total_cost()} сом"
class Drink(Dish):
    def __init__(self, name, ingredients, base_price, volume_ml):
        super().__init__(name, ingredients, base_price)
        self._volume_ml = volume_ml
    def info(self):
        return f"Напиток: {self._name}, объем {self._volume_ml} мл, цена {self.total_cost()} сом"
class Kitchen:
    def __init__(self):
        self._dishes = []
    def add_dishes(self, *dishes):
        for dish in dishes:
            self._dishes.append(dish)
    
    def find_dishes(self, **filters):
        res = self._dishes
        for key, value in filters.items():
            res = [d for d in res if getattr(d, f"_{key}", None) == value]
        return res
    def remove_dish(self, dish):
        if dish in self._dishes:
            self._dishes.remove(dish)
    def all_dishes(self):
        return self._dishes.copy()
class Restaurant:
    def __init__(self, name):
        self.name = name
        self.kitchen = Kitchen()
        self.__income = 0
    @property
    def income(self):
        return self.__income
    def order_dish(self, dish_name):
        for dish in self.kitchen.all_dishes():
            if dish._name == dish_name:
                self.__income += dish.total_cost()
                self.kitchen.remove_dish(dish)
                return True
        return False
    def menu(self):
        return [d.info() for d in self.kitchen.all_dishes()]
    
    def status(self):
        return {
            'Ресторан': self.name,
            'Доход': self.__income,
            'Оставшиеся блюда': len(self.kitchen.all_dishes())
        }
# ====== Пример использования ======
# Ингредиенты
potato = Ingredient("Картошка", 2000, 0.2)
meat = Ingredient("Мясо", 1000, 0.5)
sugar = Ingredient("Сахар", 500, 0.3)
tea = Ingredient("Чай", 300, 0.1)
# Блюда
dish1 = HotDish("Плов", {meat: 200, potato: 150}, 50, spicy_level=3)
dish2 = Dessert("Торт", {sugar: 100}, 40, sweetness=8)
dish3 = Drink("Чай зеленый", {tea: 5}, 20, volume_ml=250)
# Ресторан
rest = Restaurant("Айтишный Ресторан")
rest.kitchen.add_dishes(dish1, dish2, dish3)
# Меню
print("Меню:")
for item in rest.menu():
    print(item)
# Заказ
rest.order_dish("Торт")
# Статус
print("\nСтатус ресторана:")
print(rest.status())