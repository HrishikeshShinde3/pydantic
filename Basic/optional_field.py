from pydantic import BaseModel
from typing import Optional

class Employee(BaseModel):
    name: Optional[str] = None
     
emp = Employee()

print(emp)

