from pydantic import BaseModel, Field, ValidationError

class User(BaseModel):
    emp_id : str = Field(pattern=r"^HYD-\d{3}$")

user = User(emp_id="HYD-101")
print(user)

try:
    User(emp_id="HY-101")
except ValidationError as e:
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")
