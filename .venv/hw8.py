keywords = """False               class               from                or
None                continue            global              pass
True                def                 if                  raise
and                 del                 import              return
as                  elif                in                  try
assert              else                is                  while
async               except              lambda              with
await               finally             nonlocal            yield
break               for                 not""".split()

results = {}

for keyword in keywords:
    answer = input(f'do you know keyword "{keyword}"? (1/0):  ')
    if answer == '1':
        results[keyword] = 1
    else:
       results[keyword] = 0

total = len(keywords)
known = sum(results.values())
unknown = total - known
print(f"\n Общее количество слов:" ,  total)

percent_known = (known / total) * 100
print("Знаешь:", known)
print("Не знаешь:", unknown)

sorted_results = dict(sorted(results.items(), key=lambda x: x[1] , reverse=True))
print("\n Список по мере освоения:")

for k, v  in sorted_results.items():
    print(k, "-", v)

percent_known = (known / total) * 100
percent_unknown = (unknown / total) * 100
print(f"\n Процент знаешь: {percent_known:.2f}%")
print(f"Процент не знаешь: {percent_unknown:.2f}%)")

