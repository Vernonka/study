import datetime
from typing import Dict, List


# Вычисление дня недели (формула Зеллера)
def compute_weekday(day: int, month: int, year: int) -> int:
    if month < 3:
        month += 12
        year -= 1
    
    century = year // 100
    year_in_century = year % 100
    
    weekday = (day + (13 * (month + 1)) // 5 + year_in_century + 
               year_in_century // 4 + century // 4 + 5 * century) % 7
    
    return weekday

def calculate_person_age(birth_day: int, birth_month: int, birth_year: int) -> int:
    today = datetime.date.today()
    age = today.year - birth_year
    
    if (today.month < birth_month) or (today.month == birth_month and today.day < birth_day):
        age -= 1
    
    return age

def generate_star_pattern() -> Dict[int, List[str]]:
    patterns = {
        0: [
            "*****",
            "*   *",
            "*   *",
            "*   *",
            "*****"
        ],
        1: [
            "  *  ",
            " **  ",
            "  *  ",
            "  *  ",
            "*****"
        ],
        2: [
            "*****",
            "    *",
            "*****",
            "*    ",
            "*****"
        ],
        3: [
            "*****",
            "    *",
            "*****",
            "    *",
            "*****"
        ],
        4: [
            "*   *",
            "*   *",
            "*****",
            "    *",
            "    *"
        ],
        5: [
            "*****",
            "*    ",
            "*****",
            "    *",
            "*****"
        ],
        6: [
            "*****",
            "*    ",
            "*****",
            "*   *",
            "*****"
        ],
        7: [
            "*****",
            "    *",
            "    *",
            "    *",
            "    *"
        ],
        8: [
            "*****",
            "*   *",
            "*****",
            "*   *",
            "*****"
        ],
        9: [
            "*****",
            "*   *",
            "*****",
            "    *",
            "*****"
        ]
    }
    return patterns

def build_number_with_leading_zero(number: int, row: int, star_map: Dict[int, List[str]]) -> str:
    if number < 10:
        # Добавляем ведущий ноль для однозначных чисел
        return star_map[0][row] + " " + star_map[number][row]
    else:
        # Для двузначных чисел просто отображаем обе цифры
        tens = number // 10
        units = number % 10
        return star_map[tens][row] + " " + star_map[units][row]

def build_year_row(year_part: int, row: int, star_map: Dict[int, List[str]]) -> str:
    if year_part < 10:
        return star_map[0][row] + " " + star_map[year_part][row]
    else:
        tens = year_part // 10
        units = year_part % 10
        return star_map[tens][row] + " " + star_map[units][row]

# Отображение даты в виде звёздного табло 5x5
def show_tablo(day: int, month: int, year: int) -> None:
    stars = generate_star_pattern()
    
    # Разбиваем год на две части для красивого отображения
    year_prefix = year // 100
    year_suffix = year % 100
    
    for row in range(5):
        # Получаем строки для каждой части даты с ведущими нулями
        day_str = build_number_with_leading_zero(day, row, stars)
        month_str = build_number_with_leading_zero(month, row, stars)
        year_str = (build_year_row(year_prefix, row, stars) + " " + 
                   build_year_row(year_suffix, row, stars))
        
        print(f"  {day_str:<11}    {month_str:<11}    {year_str}")
    
# Основная функция программы
def run_birthday_analyzer() -> None:
    weekdays = ["суббота", "воскресенье", "понедельник", "вторник", 
                "среда", "четверг", "пятница"]
    
    try:
        birth_day = int(input("  Введите день (1-31): "))
        birth_month = int(input("  Введите месяц (1-12): "))
        birth_year = int(input("  Введите год: "))
    except ValueError:
        print("\nОшибка: Некорректный ввод числа!")
        return
    
    weekday_num = compute_weekday(birth_day, birth_month, birth_year)
    weekday_name = weekdays[weekday_num]

    # Проверка на високосный год
    leap = "не високосный"
    if (birth_year % 4 == 0 and birth_year % 100 != 0) or (birth_year % 400 == 0):
        leap = "високосный"
    


    age = calculate_person_age(birth_day, birth_month, birth_year)
    
    print("\nРЕЗУЛЬТАТ:\n")
    show_tablo(birth_day, birth_month, birth_year)
    
    print(f"\nДЕНЬ НЕДЕЛИ: {weekday_name.upper()}\n")
    print(f"{birth_year} год - {leap.upper()}\n")
    print(f"ВОЗРАСТ: {age}")

# Точка входа
if __name__ == "__main__":
    run_birthday_analyzer()