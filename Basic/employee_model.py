from pydantic import BaseModel

class Employee(BaseModel):
    name : str
    age : int
    salary : float
    dept : str
    is_active : bool

employee = Employee(name = "Hrishikesh", age = 26, salary = 53200.00, dept = "Ai automation", is_active = True)
print(employee)


