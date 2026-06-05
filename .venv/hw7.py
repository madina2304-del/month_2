from itertools import count


def nearest_number(numbers, target):
    sorted_list = sorted(numbers, key=lambda x: abs(x - target))
    closest = sorted_list[0]
    return(closest, sorted_list)

print(nearest_number([312, 996, 31, 1991], 1000))
print(nearest_number([5, 20.18, 103,4], 27))

nums = [1,2,3,4,5,6]
even_nums = list(filter(lambda x: x% 2 == 0, nums))
sguares = list(map(lambda x: x**2, nums))

def index_lookup(data = [1, 2, 3, 4, 5]):
    while True:
        try:
            index=input("Введите индекс:")
            if index.lower() == "выход":
                print("Выход из программы.")
                break
            index = int(index)
            print(f'Элемент под индексом {index}:{data[index]}')
        except IndexError:
            print("Ошибка;индекс вне диапазона.Доступ индексы: 0 - {len(data)-1")
            index_lookup(["яблоко", "банан", "груша", "кокос"])





attempts = 0
while attempts < 12:
    print(f"\n---Проверка{count + 1} из 12---")

    try:
       day = int(input('Введите день рождение: '))
       month = int(input('Введите мецяс рождение: '))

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

      attempts += 1

     except ValueError:
           print("Ошибка ввода:Пожайлуста, используй только цифры!")