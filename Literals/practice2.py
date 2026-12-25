from pydantic import BaseModel, field_validator, ValidationError

class Employee(BaseModel):
    name: str

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:

        if not value.replace(" ", "").isalpha():
            raise ValueError("Name must contain only alphabets")

        else:
          return value.replace(" ", "")


try:
    emp = Employee(name="Hrish ikesh ")
    print(emp)

except ValidationError as e:
    print(e.error_count())
    print(e)
