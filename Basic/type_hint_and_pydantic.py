# type hint

def add(a:int, b:int):
    return a + b
print(add("10","20"))  # python does not enforce the type hints

# pydantic validation

from pydantic import BaseModel 

class Add(BaseModel):
    a:int
    b:int

obj = Add(a="10", b="20")
print(obj.a + obj.b)



