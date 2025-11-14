# «Симуляция банка» — создать объектную модель банка, где клиенты могут:
# открывать депозиты, брать кредиты, оформлять рассрочки на товары.
# Банк должен уметь учитывать эти операции и подсчитывать свою прибыль.
# 1.класс Person
# Атрибуты: name, age, balance
# Методы: deposit(amount) — пополнение счёта.
# withdraw(amount) — снятие со счёта.
# info() — возвращает краткую информацию о клиенте.
# 2.класс Bank
# Атрибуты: name, clients — список объектов Person
# products — список активных продуктов (депозиты, кредиты, рассрочки), income — доход банка
# Методы: add_client(client), add_product(product)
# calculate_total_profit() — суммирует доходы по всем продуктам.
# 3. класс BankProduct (базовый класс)
# Атрибуты: client, amount, interest_rate, term_months
# Методы: calculate_interest() — рассчитывает сумму процентов.
# info() — краткая информация о продукте.
# 4.класс Deposit (наследник BankProduct)
# Деньги клиента передаются банку, и по окончании срока клиент получает сумму + проценты.
# Метод close_deposit() возвращает клиенту деньги и начисленные проценты.
# 5.класс Credit (наследник BankProduct)
# Банк выдаёт клиенту деньги, которые тот должен вернуть с процентами.
# Метод monthly_payment() рассчитывает ежемесячный платёж по кредиту.
# Метод close_credit() возвращает банку тело кредита и проценты (уменьшает баланс клиента).
# 6. класс Installment (Рассрочка)
# Клиент покупает товар в рассрочку (без процентов, но с комиссией).
# Атрибуты: product_name, commission_rate
# Методы: monthly_payment(), close_installment()
# class Restaurant:
#     def __init__(self, name, menu):
#         self.name = name
#         self.menu = menu
#         self.employees = []
#         self.orders = []

#     def add_employee(self, employee):
#         self.employees.append(employee)
#         print(f"Добавлен сотрудник: {employee.name}, должность: {employee.position}")

#     def add_order(self, order):
#         self.orders.append(order)
#         print("Заказ добавлен в систему ресторана.")

#     def show_employees(self):
#         print(f"Сотрудники ресторана {self.name}:")
#         for emp in self.employees:
#             emp.info()
#         print('----------')

#     def show_orders(self):
#         print(f"Заказы в ресторане {self.name}:")
#         for i, order in enumerate(self.orders, 1):
#             print(f"Заказ #{i}: {[dish.name for dish in order.dishes]}, Оплачен: {'Да' if order.is_paid else 'Нет'}")
#         print('----------')

#     def total_income(self):
#         income = sum(order.total for order in self.orders if order.is_paid)
#         print(f"Общий доход ресторана: {income} сом")
#         return income
# 1) клас персонала
class Person:
    def __init__(self, person_id, name, age, passport_number):
        self.person_id = person_id
        self.name = name
        self.age = age
        self.passport_number = passport_number
    def get_info(self):
        return f"ID: {self.person_id} | Имя: {self.name} | Возраст: {self.age} | Паспорт: {self.passport_number}"
    def is_adult(self):
        return self.age >= 18
    def update_passport(self, new_passport_number):
        self.passport_number = new_passport_number
        print(f"Паспорт обновлён: {self.passport_number}")
#2)клас банка
class Bank:
    def __init__(self, name):
        self.name = name
        self.accounts = {}
    def create_account(self, account_number, initial_balance=0):
        if account_number in self.accounts:
            raise ValueError("Счёт уже существует.")
        if initial_balance < 0:
            raise ValueError("Начальный баланс не может быть отрицательным.")
        self.accounts[account_number] = initial_balance
        print(f"Счёт {account_number} создан с балансом {initial_balance}.")
    def deposit(self, account_number, amount):
        if account_number not in self.accounts:
            raise ValueError("Счёт не найден.")
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной.")
        self.accounts[account_number] += amount
        print(f"На счёт {account_number} внесено {amount}.")
    def withdraw(self, account_number, amount):
        if account_number not in self.accounts:
            raise ValueError("Счёт не найден.")
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной.")
        if self.accounts[account_number] < amount:
            raise ValueError("Недостаточно средств.")
        self.accounts[account_number] -= amount
        print(f"Со счёта {account_number} снято {amount}.")
    def get_balance(self, account_number):
        if account_number not in self.accounts:
            raise ValueError("Счёт не найден.")
        return self.accounts[account_number]
#3)#класс банковского продукта
class BankProduct:
    def __init__(self, product_id, name, interest_rate, currency):
        self.product_id = product_id
        self.name = name
        self.interest_rate = interest_rate
        self.currency = currency
    def get_info(self):
        return f"Продукт: {self.name} | ID: {self.product_id} | Ставка: {self.interest_rate}% | Валюта: {self.currency}"
    def update_interest_rate(self, new_rate):
        if new_rate < 0:
            raise ValueError("Процентная ставка не может быть отрицательной.")
        self.interest_rate = new_rate
        print(f"Ставка обновлена до {new_rate}%.")
    def convert_currency(self, new_currency, conversion_rate):
        self.currency = new_currency
        print(f"Валюта продукта изменена на {new_currency}.")
#4. Класс депозита
class Deposit(BankProduct):
    def __init__(self, product_id, name, interest_rate, currency, term_months, amount):
        super().__init__(product_id, name, interest_rate, currency)
        self.term_months = term_months
        self.amount = amount
    def calculate_income(self):
        income = self.amount * (self.interest_rate / 100) * (self.term_months / 12)
        return round(income, 2)
    def get_deposit_info(self):
        info = self.get_info()
        return f"{info} | Срок: {self.term_months} мес. | Сумма: {self.amount} {self.currency} | Доход: {self.calculate_income()} {self.currency}"
    def early_withdrawal(self, penalty_rate):
        penalty = self.amount * (penalty_rate / 100)
        final_amount = self.amount - penalty
        print(f"Досрочное снятие: удержано {penalty} {self.currency}, возвращено {final_amount} {self.currency}")
        return round(final_amount, 2)
#5. Класс кредита
class Credit(BankProduct):
    def __init__(self, product_id, name, interest_rate, currency, amount, term_months):
        super().__init__(product_id, name, interest_rate, currency)
        self.amount = amount
        self.term_months = term_months
    def calculate_total_payment(self):
        total = self.amount * (1 + (self.interest_rate / 100) * (self.term_months / 12))
        return round(total, 2)
    def calculate_monthly_payment(self):
        total = self.calculate_total_payment()
        monthly = total / self.term_months
        return round(monthly, 2)
    def get_credit_info(self):
        info = self.get_info()
        return f"{info} | Сумма кредита: {self.amount} {self.currency} | Срок: {self.term_months} мес. | Ежемесячный платёж: {self.calculate_monthly_payment()} {self.currency} | Общая переплата: {round(self.calculate_total_payment() - self.amount, 2)} {self.currency}"
#6. Класс рассрочки
class Installment(BankProduct):
    def __init__(self, product_id, name, interest_rate, currency, amount, term_months):
        super().__init__(product_id, name, interest_rate, currency)
        self.amount = amount
        self.term_months = term_months
    def calculate_total_payment(self):
        total = self.amount * (1 + (self.interest_rate / 100) * (self.term_months / 12))
        return round(total, 2)
    def calculate_monthly_payment(self):
        total = self.calculate_total_payment()
        monthly = total / self.term_months
        return round(monthly, 2)
    def early_repayment(self, months_paid):
        if months_paid > self.term_months:
            raise ValueError("Количество оплаченных месяцев превышает срок рассрочки.")
        remaining_months = self.term_months - months_paid
        remaining_payment = self.calculate_monthly_payment() * remaining_months
        print(f"Осталось выплатить: {remaining_payment} {self.currency}")
        return round(remaining_payment, 2)
    def get_installment_info(self):
        info = self.get_info()
        return f"{info} | Сумма: {self.amount} {self.currency} | Срок: {self.term_months} мес. | Ежемесячный платёж: {self.calculate_monthly_payment()} {self.currency} | Общая переплата: {round(self.calculate_total_payment() - self.amount, 2)} {self.currency}"
