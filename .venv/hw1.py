days = ["monday", "tuesday", "wednesday","thursday","friday","saturday","sunday"]
total =  0
for day in days:
    expense = float(input(f"Расходы за {day}: "))
    total += expense
print("Итога за неделю:")


#monday = int(input("введите расходы за понедельник "))
#tuesday = int(input("введите расходы за вторник "))
#wednesday = int(input("введите расходы за среду "))
#thursday = int(input("введите расходы за четверг "))
#friday =  int(input("введите расходы за пятницу "))
#saturday = int(input("введите расходы за субботу "))
#sunday = int(input("введите расходы за воскресению "))

#summ = monday+tuesday+wednesday+thursday+friday+saturday+sunday
#print("Общая сумма составляет:", summ)

#mean = summ // 7
#print("среднее арифметическое: ", mean)