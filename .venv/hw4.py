data_tuple = ('h', 6.13, 'C', 'e', 'T', True, 'k', 'e', 3, 'e', 1, 'g')
letters = []
numbers = []
for item in data_tuple:
    if isinstance (item, str):
        letters.append(item)
    else:
        numbers.append(item)
numbers.remove(6.13)
numbers.remove(True)
letters.append(True)
numbers.insert(numbers.index(1),2)
numbers.sort()
letters.reverse()
letters[1] = 'G'
letters[4] = 'k'
numbers = [x**2 for x in numbers]
letters = tuple(letters)
numbers = tuple(numbers)
print(letters)
print(numbers)

