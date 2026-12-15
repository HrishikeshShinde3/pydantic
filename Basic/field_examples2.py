from pydantic import BaseModel, Field, ValidationError

class User_salary(BaseModel):
    name : str
    salary: float = Field( ge = 1 )

try:
    salary = User_salary(name="Hrishi", salary= 0)
    print("All working fine. Just go ahead.")


except ValidationError as e:
    errors = e.errors()
    print("Total Errors: ", len(errors))

    for index, error in enumerate(errors, start=1):

        field_name = ".".join(map(str, error["loc"]))
        
        print("Error: ", index),
        print("Field: ", field_name)
        print("Message: ", error["msg"])    
        print("Received Value: ", error["input"])