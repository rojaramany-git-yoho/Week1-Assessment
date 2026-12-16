#!/usr/bin/env python
# coding: utf-8

# TASK 1

# In[1]:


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

#   --------------------------------------------------------

import pandas as pd

# 1. Read CSV and convert salary to integer
df = pd.read_csv("employees_1.csv")
df["salary"] = df["salary"].astype(int)

# 2. Names with salary above 50,000
above_50k = []
for index, row in df.iterrows():
  if row["salary"] > 50000:
    above_50k.append(row["name"])

print("Above 50000:", above_50k)

# 3. 10% raise using map and lambda
raised = list(map(lambda x: round(x * 1.10), df["salary"]))
print("10% Raise:", raised)

# 4. Chennai employee names using filter and lambda
records = df.to_dict("records")
chennai_rows = list(filter(lambda row: row["city"] == "Chennai", records))

chennai_names = []
for row in chennai_rows:
  chennai_names.append(row["name"])

print("Chennai:", chennai_names)

#for Loop through each row
for index, row in df.iterrows():
  salary = int(row["salary"])

  # Skip if salary is 0
  if salary == 0:
    continue

  print(row["name"], salary)

  # Stop the loop completely after finding the first salary above 85,000
  if salary > 85000:
    print("Stopping: found salary above 85000")
    break
# ------------------------------------------------------

class InvalidSalaryError(Exception):
  pass
class Employee() :
    def __init__(self,name,salary):
        if salary < 0:
            raise InvalidSalaryError("Salary cannot be negative!") # This triggers the error
        self.name = name
        self.salary=salary

    def anuual_salary(self):
        Ann_salary = self.salary *12 
        return Ann_salary

    def get_details(self) :
        return self.name , self.salary,


class Manager(Employee):
    def __init__(self, name, salary, team_size):
     super().__init__ (name,salary) 
     self.team_size = team_size

    def get_details(self):
         return self.name , self.salary, self.team_size

Emp1 = Employee("Priya",50000) 
Emp2 = Manager("Deena", 40000,5)

print(Emp1.get_details())
print(Emp1.anuual_salary())
print(Emp2.get_details())


# 1. Create the custom exception


# 2. Check the salary inside Employee and raise the error if negative


try:
  emp1 = Employee("Priya", -5000) 
  print(emp1.get_details())

except InvalidSalaryError as e:
  print("Error caught:", e)

finally:
  print("Salary check finished.")


# In[2]:


get_ipython().run_cell_magic('timeit', '-n 1 -r 1', '\ntry:\n  emp1 = Employee("Priya", -5000) \n  print(emp1.get_details())\n\nexcept InvalidSalaryError as e:\n  print("Error caught:", e)\n\nfinally:\n  print("Salary check finished.")\n')


# In[ ]:




