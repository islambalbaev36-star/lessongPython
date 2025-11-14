
import datetime
def age(year_of_birth):
    current_year = datetime.datetime.now().year
    if year_of_birth < 1900 or year_of_birth > current_year:
        return "Incorrect year of birth.Enter from 1900 to" + str (current_year)
    return current_year - year_of_birth
if input.isdigit():
    year = int(input)
    result = age(year)
    print(result)
else:
    print("Пожалуста, ведите только цифры!")    



