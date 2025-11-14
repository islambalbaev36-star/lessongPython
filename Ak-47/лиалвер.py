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
def starts_with_any(text: str, prefixes) -> bool:
    """Возвращает True, если text начинается с любого префикса из списка prefixes."""
    return any(text.startswith(p) for p in prefixes)
def ends_with_any(text: str, suffixes) -> bool:
    """Возвращает True, если text заканчивается любым суффиксом из списка suffixes."""
    return any(text.endswith(s) for s in suffixes)
# Пример использования (из условия)
filename = 'spam.txt'
url = 'http://www.python.org'
# Примеры шаблонов
file_extensions = ['.txt', '.pdf', '.py', '.jpg']
url_schemes = ['http://', 'https://', 'ftp://', 'mailto:']
# ------------------------------
# 2) Игра "Угадай число"
# ------------------------------
def guess_number_game(low=1, high=100):
    """
    Компьютер загадывает число в диапазоне [low, high].
    Пользователь вводит попытки до угадывания. Подсказываем выше/ниже.
    В конце выводим число попыток.
    """
    # low  используется для описания чего-либо с небольшой высотой, глубиной, громкостью или уровнем
    #high имеет несколько значений: физически "высокий" (например, гора или здание), "высокий" уровень (например, качества или оценки)
    target = random.randint(low, high)
    attempts = 0
    print(f"Я загадал число от {low} до {high}. Попробуйте угадать!")
    #randint генерирует случайное целое число в заданном диапазоне [a, b], включая оба числа a и b. 
    while True:
        attempts += 1
        try:
            guess_str = input(f"Попытка #{attempts}. Введите число: ").strip()
            guess = int(guess_str)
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
# attempt означает пытаться, стараться, пробовать или делать попытку.        
# ------------------------------
# 3) Генератор пароля
# ------------------------------
def generate_password(n: int) -> str:
    """
    Генерирует случайный пароль длиной n символов.
    Использует буквы (верхний/нижний регистр), цифры и спецсимволы.
    """
    if n <= 0:
        return ""
    pool = string.ascii_letters + string.digits + string.punctuation
    # Используем SystemRandom для более качественной энтропии, но модуль random тоже используется:
    sysrand = random.SystemRandom()
    return ''.join(sysrand.choice(pool) for _ in range(n))
low = 1 high = 100 target = random.randint(low, high) attempts = 0 print(f"Я загадал число от {low} до {high}. Попробуйте угадать!") while True: attempts += 1 try: guess_str = input(f"Попытка #{attempts}. Введите число: ").strip() guess = int(guess_str) почему этот код не запускается в пайтхоне except ValueError: print("Пожалуйста, вводите целое число.") attempts -= 1
 # не считать неверный формат как попытку continue if guess < target: print("Число должно быть выше.") elif guess > target: print("Число должно быть ниже.") else: print(f"Молодец! Вы угадали число {target} за {attempts} попыток.") break
