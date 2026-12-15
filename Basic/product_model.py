from pydantic import BaseModel

class Product(BaseModel):
    name : str
    price : float
    quantity : int

product = Product ( name = "Laptop", price = "55000", quantity = "2")

print(product)

print()

print(type(product.name))
print(type(product.price))
print(type(product.quantity))