from pydantic import BaseModel, ValidationError

class Employee(BaseModel):
    name : str
    skills:list[str]
    experience : dict[int,str]
    projects : tuple[str]
    # lang : frozenset[int]

try:
    employee = Employee(name = "Ram", 
                    skills = ["Pydantic", "Python","React","JS"],
                    experience = {1 : "Python", 2 : "SQL"},
                    projects = ('s'),
                     )
    print(employee)
except ValidationError as e:
    for err in e.errors():
        print(f"Field : {err['loc']}, 'Type' : {err['type']}, 'msg' : {err['msg']}")
