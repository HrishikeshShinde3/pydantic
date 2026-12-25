from pydantic import BaseModel, ValidationError

class Address(BaseModel):
    city : str
    pincode : str

class Employee(BaseModel):
    name : str
    emp_id : str
    address : Address


try:
    emp1= Employee(name="Ekka", emp_id="HYD1012", 
               address= { "city":"Nashik", "pincode":"4221014"})

    address1 = Address(city="Pune",pincode="412033")
    print(emp1.model_dump_json())

except ValidationError as e:
    print("Total errors :", e.error_count())

    for error in e.errors():
        print("Field :",error['loc'])
        print("Error message :", error["msg"])
        print("Error type :", error['type'])



