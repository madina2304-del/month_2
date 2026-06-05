#списки-List,кортежы-tuple, Индексы и срезу, Встроенные функциик наборам элементов
#списковые включение List comprechension.

#list_objecst = [12, "madina",'python',45,89, True,False,7, 'geeks']
#print(list_objecst)
"""edit"""
#list_objecst[1], list_objecst[-1] =lest_objecst[-1], lest_objecst[1]
#lest_objecst[0] = 22
#list_objecst[2] += 5
#list_objecst[1] += 'KG'
#list_objecst.sort()

"""add"""
#list_objecst.append(99)
#list_objecst.insert(0, 0.1)
#list_objecst.extend([100, 101, 102])
#list_objecst += [99.1, 99.2, 99.3]
#print(list_objecst)

"""delete"""
#list_objecst.remove(67)
#delete = list_objecst.pop(-1)
##del list_objecst [:2]
#list_objecst.clear()        #полносьтю очистить

"""срезы [start: stop:step"""
#print(list_objecst[2:3:4])
#print('apple'[::-1])
#print(list_objecst[::2])
##print(list_objecst[0:2:1])
#print(lest_objecst[:2])
#print(list_objecst[2:5])
#ptint(lest_objecst[-2:])
#print(list_objecst[:])
#print(list_objecst[::2])
#print(list_objecst[1::-1])

"""индексы"""
#print(list_objecst[0])
#print(list_objecst[1])
#print(list_objecst[-1])
#print(list_objecst[-2])
#print(list_objecst[1][0])
#lest_objecst = [0, 45.89, 7, 67, 90, 0.3]
#print(lest_objecst)

"""list comprehension в python? [обьект цикл условия """
#lest_objecsts2 = [obj+1 for obj in lest_objecst if obj < 50]
#print(lest_objecsts2)

"""Встроенные ункции к наборам элементов"""
#print(len(lest_objecst))
#print(all(lest_objecst))
#print(any(lest_objecst))
#print(sum(lest_objecst))
#print(min(lest_objecst))
#print(max(lest_objecst))
 name_1 = 'jack'
print(name_1)