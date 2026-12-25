from pydantic import BaseModel, Field, ValidationError

class Marks(BaseModel):
    marks : tuple[int, ...] = Field(min_length=3, max_length=5)

try:
    mark = Marks(marks= (1,2,3,4,5,6))
    print(mark)
except ValidationError as e:
    print("Total errors :" ,e.error_count())

    for error in e.errors():
        print("Error field :", error['loc'][0])
        print("Error msg", error['msg'])
        print("Error type", error["type"])


