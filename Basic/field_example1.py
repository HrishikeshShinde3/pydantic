from pydantic import BaseModel, Field, ValidationError

class User_age(BaseModel):
    age: int = Field(ge=18, le=60)

try:
    user = User_age(age=15)
    print(user)

except ValidationError as e:
    errors = e.errors()

    # Display total number of errors
    print(f"Total Errors: {len(errors)}")

    # Display each error in readable format
    for index, error in enumerate(errors, start=1):
        field_name = ".".join(map(str, error["loc"]))

        print(f"\nError {index}:")
        print(f"Field: {field_name}")
        print(f"Message: {error['msg']}")
        print(f"Received Value: {error['input']}")