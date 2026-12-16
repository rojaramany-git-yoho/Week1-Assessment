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
