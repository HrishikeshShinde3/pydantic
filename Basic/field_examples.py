from pydantic import BaseModel, Field, ValidationError

class Product(BaseModel):
    name: str
    price: float = Field(ge = 1)
    quantity: float

try:
    product = Product(
            name="Laptop",
            price="2.500",
            quantity="1.25"
        )
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],err['type'],err['msg'])
