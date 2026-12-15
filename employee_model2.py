# Create a Pydantic model called Employee.

# Requirements:
# 1. Create an Employee class inheriting from BaseModel.
# 2. Define these fields:
# Field	Type
# emp_id	int
# name	str
# age	int
# department	str
# salary	float

# 3. Create three employee objects.
# 4. Print each employee's name and salary.
# 5. Increase the first employee's salary by 10%.
# 6. Convert the first employee object into a dictionary
# 7. Print the type of the resulting dictionary.


from pydantic import BaseModel

class Employee(BaseModel):
    emp_id: int
    name: str
    age: int
    department: str
    salary: float

# Create three employee objects
employee1 = Employee(emp_id=1, name="Alice", age=30, department="HR", salary=50000.0)
employee2 = Employee(emp_id=2, name="Bob", age=25, department="IT", salary=60000.0)
employee3 = Employee(emp_id=3, name="Charlie", age=28, department="Finance", salary=55000.0)

# print each employees name and salary

print(employee1.name, employee1.salary)
print(employee2.name, employee2.salary)
print(employee3.name, employee3.salary)

# 5. Increase the first employee's salary by 10%.

def Salary_increment(salary):
     return salary * 0.1
Incremented_Salary = Salary_increment(employee1.salary)
print(employee1.salary + Incremented_Salary)

# 6. Convert the first employee object into a dictionary

data = employee1.model_dump()
print(type(data))
print(data)