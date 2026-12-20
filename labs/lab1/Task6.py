day = int(input("Введите ваш день рождения: "))
month = int(input("Введите ваш месяц рождения: "))
year = int(input("Введите ваш год рождения: "))

if month in [1, 3, 5, 7, 8, 10, 12]:
    max_days = 31
elif month in [4, 6, 9, 11]:
    max_days = 30
elif month == 2:
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        max_days = 29
    else:
        max_days = 28
else:
    max_days = 0

if month < 1 or month > 12 or day < 1 or day > max_days:
    print("Такой даты не существует")
else:
    if month == 1:
        if day < 20:
            print("Козерог")
        else:
            print("Водолей")
    elif month == 2:
        if day < 19:
            print("Водолей")
        else:
            print("Рыбы")
    elif month == 3:
        if day < 21:
            print("Рыбы")
        else:
            print("Овен")
    elif month == 4:
        if day < 20:
            print("Овен")
        else:
            print("Телец")
    elif month == 5:
        if day < 21:
            print("Телец")
        else:
            print("Близнецы")
    elif month == 6:
        if day < 22:
            print("Близнецы")
        else:
            print("Рак")
    elif month == 7:
        if day < 23:
            print("Рак")
        else:
            print("Лев")
    elif month == 8:
        if day < 23:
            print("Лев")
        else:
            print("Дева")
    elif month == 9:
        if day < 23:
            print("Дева")
        else:
            print("Весы")
    elif month == 10:
        if day < 24:
            print("Весы")
        else:
            print("Скорпион")
    elif month == 11:
        if day < 22:
            print("Скорпион")
        else:
            print("Стрелец")
    elif month == 12:
        if day < 22:
            print("Стрелец")
        else:
            print("Козерог")  