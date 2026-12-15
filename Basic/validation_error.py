from pydantic import BaseModel, ValidationError

class Product(BaseModel):
    name: str
    price: float
    quantity: int

try:
    product = Product(
        name="Laptop",
        price="55000",
        quantity="3"
    )
except ValidationError as e:
    print(e)

print(type(product.price))
print(type(product.quantity))
