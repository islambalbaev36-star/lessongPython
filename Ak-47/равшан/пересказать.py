# 1. Хранение данных
# Данные пользователей хранятся в словаре Python:
users={
"Islam": {"password": "1234", "balance": 5800.0},
"Zahro": {"password": "qwerty", "balance": 200.0}
}
# 2. Регистрация
# • Пользователь вводит логин и пароль.
# • Если логин уже существует, регистрация отклоняется.
# • После успешной регистрации у клиента баланс равен 0.
# 3. Авторизация
# • Пользователь вводит логин и пароль.
# • Если данные корректны, выполняется вход.
# • Иначе выводится сообщение об ошибке.
# 4. Операции после входа
# После успешного входа клиент может:
# • Проверить баланс
# • Пополнить счёт
# • Снять деньги
# • Выйти из аккаунта
# 5. Ограничения
# • Пополнение и снятие возможны только положительными числами.
# • При снятии сумма не должна превышать текущий баланс.
# • В случае ошибки выводится соответствующее сообщение.
# 6. Главное меню
# При запуске программы отображаются варианты:
# 1 — Войти
# 2 — Зарегистрироваться
# 3 — Выйти из программы
import sys
import getpass

# Начальные данные пользователей (по условию)
users = {
    "Islam": {"password": "1234", "balance": 5800.0},
    "Zahro": {"password": "qwerty", "balance": 200.0}
}

def input_non_empty(prompt):
    while True:
        s = input(prompt).strip()
        if s:
            return s
        print("Ввод не может быть пустым. Попробуйте ещё раз.")

def register():
    print("\n--- Регистрация ---")
    login = input_non_empty("Введите логин: ")
    if login in users:
        print("Ошибка: пользователь с таким логином уже существует.")
        return
    # Можно использовать getpass для пароля (не показывает ввод)
    password = getpass.getpass("Введите пароль: ").strip()
    if not password:
        print("Ошибка: пароль не может быть пустым.")
        return
    users[login] = {"password": password, "balance": 0.0}
    print(f"Пользователь '{login}' успешно зарегистрирован. Баланс = 0.00")

def authorize():
    print("\n--- Вход в систему ---")
    login = input_non_empty("Логин: ")
    # если логина нет — сразу сообщение
    if login not in users:
        print("Ошибка: пользователь не найден.")
        return None
    password = getpass.getpass("Пароль: ").strip()
    if password != users[login]["password"]:
        print("Ошибка: неверный пароль.")
        return None
    print(f"Вход выполнен. Добро пожаловать, {login}!")
    return login

def show_balance(login):
    bal = users[login]["balance"]
    print(f"Текущий баланс: {bal:.2f}")

def deposit(login):
    print("\n--- Пополнение счёта ---")
    s = input("Введите сумму для пополнения: ").strip()
    try:
        amount = float(s)
    except ValueError:
        print("Ошибка: введите корректное число.")
        return
    if amount <= 0:
        print("Ошибка: сумма должна быть положительной.")
        return
    users[login]["balance"] += amount
    print(f"Пополнение успешно. Новый баланс: {users[login]['balance']:.2f}")

def withdraw(login):
    print("\n--- Снятие денег ---")
    s = input("Введите сумму для снятия: ").strip()
    try:
        amount = float(s)
    except ValueError:
        print("Ошибка: введите корректное число.")
        return
    if amount <= 0:
        print("Ошибка: сумма должна быть положительной.")
        return
    if amount > users[login]["balance"]:
        print("Ошибка: недостаточно средств.")
        return
    users[login]["balance"] -= amount
    print(f"Операция выполнена. Новый баланс: {users[login]['balance']:.2f}")

def account_menu(login):
    while True:
        print("\n--- Меню аккаунта ---")
        print("1 — Проверить баланс")
        print("2 — Пополнить счёт")
        print("3 — Снять деньги")
        print("4 — Выйти из аккаунта")
        choice = input("Выберите действие: ").strip()
        if choice == "1":
            show_balance(login)
        elif choice == "2":
            deposit(login)
        elif choice == "3":
            withdraw(login)
        elif choice == "4":
            print(f"Вы вышли из аккаунта '{login}'.")
            break
        else:
            print("Неверный выбор, попробуйте снова.")

def main_menu():
    while True:
        print("\n=== Главное меню ===")
        print("1 — Войти")
        print("2 — Зарегистрироваться")
        print("3 — Выйти из программы")
        choice = input("Выберите пункт: ").strip()
        if choice == "1":
            user = authorize()
            if user:
                account_menu(user)
        elif choice == "2":
            register()
        elif choice == "3":
            print("Спасибо за использование. До свидания!")
            sys.exit(0)
        else:
            print("Неверный выбор, введите 1, 2 или 3.")

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\nПрограмма завершена (Ctrl+C).")
        


