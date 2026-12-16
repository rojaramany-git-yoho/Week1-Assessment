import pandas as pd

df =pd.read_csv("employees_1.csv",skipinitialspace=True)

def bonus(salary, rate=0.1, *extras, **options):
    total = salary*rate + sum(extras)
    if "cap" in options:
         total = min(total,options["cap"])
    return total 
print("Name\tCalculated Bonus (with extras & cap=7000)")

for index,x in df.iterrows():
    emp_bonus = bonus(x["salary"], 0.1, 1000, cap=7000)  
    print(x["name"],"-->", emp_bonus)

  