while True:
    word = input("Введите слово : ")

    if word.lower() == 'exit':
        break

    vowels = "aeiouAEIOUаеёиоуыэюяАЕЁИОУЫЭЮЯ"

    total = len(word)
    vowel_count = 0
    consonant_count = 0

    for letter in word:
        if letter.isalpha():
            if letter in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

    print("Количество букв:", total)
    print("Гласных букв:", vowel_count)
    print("Согласных букв:", consonant_count)

    if total > 0:
        v_percent = (vowel_count / total) * 100
        c_percent = (consonant_count / total) * 100

        print(f"Гласные/Согласные: {v_percent:.2f}% / {c_percent:.2f}%")

