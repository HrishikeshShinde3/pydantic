from pydantic import BaseModel

class Dtype_user(BaseModel):
    age : int
    salary : float

data = Dtype_user(age = "25", salary = "50000")

print(data)
print(type(data.age))
print(type(data.salary))

