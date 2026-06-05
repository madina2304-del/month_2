
from calendar import month

day = int(input('Введите день рождение: '))
month = int(input('Введите мецяс рождение: '))
if month <1 or month > 12 or day < 1:
    print("Неверная дата")
elif month == 2 and day  > 29:
    print("Неверная дата")
elif month in [4, 6, 9, 11] and day > 30:
    print("Неверная дата")
elif day > 31:
    print("Неверная дата")
if (day >=21 and month == 3) or (day >= 20 and month == 4):
    print("Овен")
elif (day >=21 and month == 4) or (day >= 21 and month == 5):
    print("Телец")
elif(day >= 22 and month == 5) or (day >= 21 and month == 6):
    print("Близницы")
elif (day >= 22 and month == 6) or (day >= 22 and month == 7):
    print("Рак")
elif (day >= 23 and month == 7) or (day >= 21 and month == 8):
    print("Лев")
elif (day >= 22 and month == 8) or (day >= 23 and month == 9):
    print("Дева")
elif (day>= 24 and month == 9) or (day >= 23 and month == 10):
print("Весы")
elif (day >= 24 and month == 10) or (day >= 22 and month == 11):
print("Скорпион")
elif (day >= 23 and month == 11) or (day >= 22 and month == 12):
print("Стрелец")
elif (day >= 23 and month == 12) or (day >= 20 and month == 1):
print("Козерог")
elif (day >= 21 and month == 1) or (day >= 19 and month == 2):
print("Водолей")
elif (day >= 20 and month == 2) or (day >= 20 and month == 3):
print("Рыбы")
else:
print("Неверная дата")