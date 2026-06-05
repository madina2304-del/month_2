#en_ru = "qwertyuiop[]asdfghjkl;'zxcvbnm,./"
#ru_en = "йцукенгшщзхъфывапролджэячсмитьбю."

#layout = str.maketrans(en_ru + ru_en, ru_en + en_ru)

#while True:
#    word = input("введите слово: (для выхода нажмите 'q') ")

   # if word == 'q':
  #      print("программа завершена")
 #       break

#    result = word.lower().translate(layout)
  #  print(result)




def calculate_discount(hw_points, test_points):
    if 65<= hw_points <= 80 and 75 <= test_points <= 100:
        return 3000
    elif 65 <= hw_points <= 80 and 55 <= test_points <= 74:
        return 2500
    elif 45 <= hw_points <= 64 and 75 <= test_points <= 100:
        return 2000
    elif 45 <= hw_points <= 64 and 55 <= test_points <= 74:
        return 1000
    else:
        return 0

dz = int(input("Введите баллы за дз:"))
test = int(input("Введите баллы за контрольные:"))
result = calculate_discount(dz, test)
print(f'Сумма скидки: {result} сом')





