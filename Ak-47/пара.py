#1)Вам нужно прверить начола и конец строки на присуствие неких текстовых шаблонов, таких как раширения файлов, схемы URL и т. д.
filename = 'spam.txt'
url = 'http://www.python.org'
#2) Написать "функцию угадай число",использую imprt random, пользователь дольжен отгадать число чтол задоёт компьютер, компьютер задаёт число от 1 до 100. 
# Например, компьбтер задаёт число 10, а человек ввел число 50,то мы должны писать ему "число должно быть ниже" и наоборот, а если угадал то выводим "молодец" и показать сколько попыток он зделал.
#3) Генератор пароля 
# Создайте функцию, котороя генерирует случайный пароль длиной N символов. Используйте модуль random и буквы/спецальные символов.
#4)Проверка полиндрома. Напишите функцию, которая проверяет, является ли введёная строка полиндромом (читается одинаково с начала и с конца).
import random
import string
# ------------------------------
# 1) Проверка начала/конца строки по шаблонам
# ------------------------------
# def starts_with_any(text: str, prefixes) -> bool:
#     """Возвращает True, если text начинается с любого префикса из списка prefixes."""
#     return any(text.startswith(p) for p in prefixes)
# def ends_with_any(text: str, suffixes) -> bool:
#     """Возвращает True, если text заканчивается любым суффиксом из списка suffixes."""
#     return any(text.endswith(s) for s in suffixes)
# # Пример использования (из условия)
# filename = 'spam.txt'
# url = 'http://www.python.org'
# # Примеры шаблонов
# file_extensions = ['.txt', '.pdf', '.py', '.jpg']
# url_schemes = ['http://', 'https://', 'ftp://', 'mailto:']
# ------------------------------
# 2) Игра "Угадай число"
# ------------------------------
import random

target = random.randint(1, 100)
attempts = 0
print(f"Я загадал число от 1 до 100. Попробуйте угадать!")
while True:
    attempts += 1
    try:
        guess_str = input(f"Попытка #{attempts}. Введите число: ").strip()
        guess = int(guess_str)  # Преобразуем ввод в число
    except ValueError:
        print("Пожалуйста, вводите целое число.")
        attempts -= 1  # не считать неверный формат как попытку
        continue
    if guess < target:
        print("Число должно быть выше.")
    elif guess > target:
        print("Число должно быть ниже.")
    else:
        print(f"Молодец! Вы угадали число {target} за {attempts} попыток.")
        break
    

# ------------------------------
# 3) Генератор пароля
# ------------------------------
# def generate_password(n: int) -> str:
#     """
#     Генерирует случайный пароль длиной n символов.
#     Использует буквы (верхний/нижний регистр), цифры и спецсимволы.
#     """
#     if n <= 0:
#         return ""
#     pool = string.ascii_letters + string.digits + string.punctuation
#     # Используем SystemRandom для более качественной энтропии, но модуль random тоже используется:
#     sysrand = random.SystemRandom()
#     return ''.join(sysrand.choice(pool) for _ in range(n))

# # ------------------------------
# # 4) Проверка палиндрома
# # ------------------------------
# def is_palindrome(s: str) -> bool:
#     """
#     Проверяет, является ли строка палиндромом.
#     Игнорирует пробелы, знаки препинания и регистр (оставляет только буквенно-цифровые символы).
#     """
#     filtered = ''.join(ch.lower() for ch in s if ch.isalnum())
#     return filtered == filtered[::-1]
# # 
# # ------------------------------
# # Демо / меню для запуска
# # ------------------------------
# def demo_checks():
#     print("=== Демонстрация проверки начала/конца ===")
#     print(f"filename = {filename!r}")
#     print(f"endswith any {file_extensions} -> {ends_with_any(filename, file_extensions)}")
#     print(f"url = {url!r}")
#     print(f"starts with any {url_schemes} -> {starts_with_any(url, url_schemes)}")
#     print()

# def demo_password_and_palindrome():
#     print("=== Демо: генерация пароля ===")
#     print("Пароль длиной 12:", generate_password(12))
#     print()
#     print("=== Демо: палиндромы ===")
#     examples = [
#         "А роза упала на лапу Азора",
#         "Madam, I'm Adam",
#         "Hello, world"
#     ]
#     for ex in examples:
#         print(f"{ex!r} -> {'палиндром' if is_palindrome(ex) else 'не палиндром'}")

# def main_menu():
#     while True:
#         print("\nВыберите действие:")
#         print("1 — Демонстрация проверки начала/конца (task #1)")
#         print("2 — Игра 'Угадай число' (task #2)")
#         print("3 — Сгенерировать пароль (task #3)")
#         print("4 — Проверить палиндром (task #4)")
#         print("5 — Выйти")
#         choice = input("Номер: ").strip()
#         if choice == '1':
#             demo_checks()
#         elif choice == '2':
#             guess_number_game(1, 100)
#         elif choice == '3':
#             try:
#                 n = int(input("Введите желаемую длину пароля: ").strip())
#             except ValueError:
#                 print("Неверный ввод. Ожидается целое число.")
#                 continue
#             print("Сгенерированный пароль:", generate_password(n))
#         elif choice == '4':
#             s = input("Введите строку для проверки: ")
#             print("Палиндром" if is_palindrome(s) else "Не палиндром")
#         elif choice == '5':
#             print("Выход.")
#             break
#         else:
#             print("Неверный выбор. Введите 1-5.")

