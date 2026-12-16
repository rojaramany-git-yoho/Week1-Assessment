import csv

def bonus(salary, rate=0.1, *extras, **options):
    total = salary * rate + sum(extras)
    if "cap"  in options:
        total = min(total, options["cap"])
    return total

with open("employees_1.csv","r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        sal = float(row["salary"])
        print(row["name"], "->", bonus(sal, 0.1, 1000, cap=7000))