from pydantic import BaseModel, ValidationError
from pydantic import ConfigDict
from pydantic import ValidationError
from pydantic import Field

class employee(BaseModel):
    model_config = ConfigDict(strict=True)

    emp_id : int
    name : str
    age : int
    salary : float = Field(strict=False)
    is_active : bool

try:
    emp = employee(emp_id=101, name="ram", age=23, salary=29000.50, is_active=True)
    print(emp)

except ValidationError as e:
    print("Total errors", e.error_count())

    for error in e.errors():
        print("Field errors in : ", error['loc'][0])
        print("Error type :", error['type'])
        print("Error msg: ", error['msg'])
  



