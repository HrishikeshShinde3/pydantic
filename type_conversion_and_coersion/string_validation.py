from pydantic import BaseModel, Field, ValidationError, StringConstraints
from typing import Annotated
class Candidate(BaseModel):
    candidate_id : str = Field(pattern=r"^CAN-\d{4}$")          #CAN-1234
    full_name : str = Field(min_length=3, max_length=50)
    username : Annotated[str, StringConstraints(to_lower=True, strip_whitespace=True)]
    password : str = Field(min_length=8, max_length=20)
    country_code : str = Field(pattern=r"^\+\d{2}$")
try:
    candidate = Candidate(candidate_id="CAN-2341", full_name="Hrishikesh",username="  the.RuSHya  ", password="12345678",country_code="+91")
    print(candidate)
except ValidationError as e:
    print("Total errors :", e.error_count())

    for error in e.errors():
        print("Error field :", error["loc"][0])
        print("Error msg", error["msg"])
        print("Error type", error["type"])