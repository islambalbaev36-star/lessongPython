# Каждый тур имеет свою цену,длительность,статус(доступен/забронирован)и клиента,который его купил.
# Клиенты могут вид доступные туры,бронировать и оплачивать их.
# Агентство может смотреть общие высу и управлять турами.

# 1. Класс Тур
# Инкапсулированный класс,представляющий один тур.
# Атрибуты:
# __идентификатор—уникальный номер тура(инкапсулированный,доступ только через свойство);
# __цена—цена тура(инкапсулированный,управляется через@свойство);
# _забронировано—защищённый атрибут(Истинный/ЛОЖЬ);
# _клиент—текущий клиент или Никто;
# _дней—количество дней тура.

# Методы:
# книга(клиент) —бронирует тур,делает его недоступным,если клиент оплатил.
# отмена_бронирования() —отменяет бронь,делает тур доступным.
# информация() —краткая информация о тип.

# Свойства:
# цена—через@свойство и@сеттер(цена не может быть ниже 5000 сом).
# идентификатор—только для чтение.

# 2. Класс Клиент
# Атрибуты:
# имя—имя клиента;
# баланс—баланс клиента.

# Методы:
# платить(количество) —помещать баланс,если хватает денег;
# добавить_баланс(количество) —пополнение счёта;
# информация() —возвращает линии с по месту и балансом.


# 3. Класс Агентство
# Атрибуты:
# имя—название доставки;
# туры—список объектов Тур;
# _доход—защищённый атрибут(доход доставки).

# Методы:
# добавить_тур(тур) —Акция новый тур;
# показывать_доступные_туры() —показывает все свободные туры;
# книжный_тур(клиент,идентификатор тура) —бронирует тур для клиента;
# отменить все бронирования() —отменяет все активные брони;
# показывать_статус() —показывает состояние всех туров и текущую высу.
class Tour:
    def __init__(self, id, price, days):
        self.__id = id 
        self.__price = price 
        self._is_booked = False 
        self._client = None 
        self._days = days 
    
    @property
    def id(self):
        return self.__id
    
    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value >= 5000:
            self.__price = value
        else:
            print("цена не может быть ниже 5000 сом")

    def book(self, client): #бронирует тур, делает его недоступным, если клиент оплатил.
        pass 
    def cancel_booking(self): #отменяет бронь, делает тур доступным.
        pass 
    def info(self): #краткая информация о туре. 
        pass 
class Client:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance

    def pay(self, amount):

        if self.balance >= amount:
            self.balance -= amount
            return True
        return False

    def add_balance(self, amount):
        if amount > 0:
            self.balance += amount
    def info(self):
        return f"Клиент: {self.name}, Баланс: {self.balance} сом"
class Agency:
    def __init__(self, name):
        self.name = name
        self.tours = []
        self._income = 0
    def add_tour(self, tour):
        self.tours.append(tour)
    def show_available_tours(self):
        return [tour.info() for tour in self.tours if not tour._is_booked]
    def book_tour(self, client, tour_id):
        for tour in self.tours:
            if tour.id == tour_id:
                if not tour._is_booked:
                    if client.pay(tour.price):
                        tour._is_booked = True
                        tour._client = client
                        self._income += tour.price
                        print(f"Тур {tour_id} успешно забронирован клиентом {client.name}.")
                        return
                    else:
                        print("Недостаточно средств у клиента.")
                        return
                else:
                    print("Тур уже забронирован.")
                    return
        print("Тур с таким ID не найден.")
        return
    def cancel_all_bookings(self):
        for tour in self.tours:
            tour.cancel_booking()
    def show_status(self):
        tours_info = [tour.info() for tour in self.tours]
        return f"Агентство: {self.name}, Доход: {self._income} сом\n" + "\n".join(tours_info)
    