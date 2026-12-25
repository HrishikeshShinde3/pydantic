from pydantic import BaseModel, ValidationError

class Str_to_bool(BaseModel):

    is_active : bool

try:
    data = Str_to_bool(is_active = "Yes")
    print(data)
    print(type(data.is_active))

except ValidationError as e:
    print("Total errors : ", e.error_count())

    for error in e.errors():
        print("Field :", error['loc'][0])
        print("Error type :", error['type'])
        print("Message:", error["msg"])
