def bmi(weight, height):
    imt = weight / (height ** 2)
    if imt <= 18.5:
        return "Недостаточный вес"
    elif imt <= 25.0:
        return "Нормальный"
    elif imt <= 30.0:
        return "Избыточный вес"
    else:
        return "Ожирение"
print(bmi(70, 1.75))  # Результат: Нормальный

