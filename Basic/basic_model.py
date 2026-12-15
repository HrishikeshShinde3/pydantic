from pydantic import BaseModel 


class Student(BaseModel):
  name: str
  age : int
  email : str

student = Student(
  name = "ram",
  age = "abc",
  email= "ram@gmail.com"
)

print(student)