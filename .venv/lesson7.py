#lambda функции. обработка исключений.
#lambda parameters: expression

def get)obj_index(iterable: str | list | tuple, indx: str):
    try:
        ptint(f'объектт: {iterable}\n'
              f'под индексом 2{indx} находится:'
              f'"{iterable[int(indx)]}"')
    except Exception as error:
        print(f'вводите числа от 0 до {len(interable)-1}\n({error}')

#    except IndexError:
#        print(f'вводите индекс от 0 до {len(iterable) }')
#    except TypeError:
#        print('нельзя вводить ничего кроме целых чисел!')

cities =
while True:
    index_in = input('enter index: ')
    get_obj_by_index(index_in)
#lambda_def = lambda n1, n2: n1 + n2
#print(lambda_def(2,3))


#def def_func(n1, n2):
#    return n1 + n2
#print(def_func(2, 3))


#def up_first_letter(word: str) -> str:
 #   return word.title()


#def show_words(funk, words):
  # for i in words:
 #       print(func(i))


#cities = ['bishkek', 'tokmot', 'korakol']
#print(cities)

#sorted, filter, map

#filter_cities = list(filter(lambda word: word.endswith('k'), cities))
#print(filter_cities)

#map_cities = list(map(lambda word: word.upper(), cities))
#print(map_cities)

#sorted_sities = sorted(cities, key=lambda word: word[-1])   #key-это
#sorted_sities = sorted(cities, key=len)
#print(sorted_sities)
#showp_words(lambda word: word.title(), cities)
#show_words(up_first_letter, cities)
#show_words(len,citiers)