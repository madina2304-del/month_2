data = ("O!", "Megacom", "0705", "Beeline","0550", "0770", "Katel", "0510", "Fonex", "0543")

designations = []
codes = []

for item in data:
    if item.isdigit():
        codes.append(item)
    else:
        designations.append(item)
operators = dict(zip(designations, codes))
for key in operators:
    operators[key]={operators[key]}
operators.pop("Katel")
operators.pop("Fonex")

operators["O!"].update(['0700', '0500', '0705'])
operators["Megacom"].update(["0999", "0555", "0550"])
operators["Beeline"].update(["0222", "0777", "0770"])
for key, value in operators.items():
    print(f'{key}-{value}')
