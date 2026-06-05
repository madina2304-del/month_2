#Логический тип данных-bool. Операторы: условные, сравнение, логические.







#""""операторы сравнение"""""
#print('python' == 'Python')
#print('python' == 'python')
#print(2==3)
#print(2!=3)
#print(2>3)
#print(2<3)
#print(2>=2)
#print(2<=2)

#"""логические операторы"""
#print(10>5 and 15<20)
#print(10>25 and 15<20)
#print(2>0.3 or 1>5)
##print(not 2>1)


time = input('введите время суток: ').lower()

if time == 'morning' or time =='утро':
    print  ('good morning')
elif time == 'day' or time == 'день':
    print ('good afternoon')
elif time == 'evening' or time == 'вечер':
    print  ('good evening')
else:
    print('hello')


 temperatura = int(input("enter temp: "))
 if temperatura >= -30 and temperatura <= 0:
     print ('холодно')
elif temperatura >= 1 and temperatura <= 15:
     print('холодно')
elif   16 <= temperatura <= 25:
     print('тепло')
elif  26 <=  temperatura <= 40
     print('жарко')
else:
     print(f'несовместимая с жизнью: {temperatura}')



