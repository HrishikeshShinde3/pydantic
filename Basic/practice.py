# Field	Type
# order_id	int
# customer_name	str
# product_name	str
# price	float
# quantity	int
# is_delivered	bool

# Requirements:
# 1. Create an Order class using BaseModel.
# 2. Create one valid order.
# 3. Print the total order amount (price × quantity).
# 4. Try passing "abc" as price.
# 5. Enable assignment validation.
# 6. Try changing quantity to "hello" after object creation.

from pydantic import BaseModel, ValidationError, Field, ConfigDict

class Order(BaseModel):

    model_config = ConfigDict(validate_assignment=True)

    order_id :	int
    customer_name :	str
    product_name :	str
    price :	float
    quantity :	int = Field("abc", validate_default=False)
    is_delivered :	bool
try:
    order = Order( order_id=101, 
                customer_name='ram',
                product_name='mobile',
                price=205.23,
                is_delivered=True)
except ValidationError as e:
    print(e)

order.quantity = "abc"

print(order)