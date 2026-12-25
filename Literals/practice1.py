from pydantic import BaseModel, Field, ValidationError
from typing import Literal

# Build an OnlineOrder Pydantic model with the following requirements.

# Field	Type	Requirements
# order_id	int	Required
# customer_name	str	Required, minimum 3 characters
# payment_method	Literal	"""UPI"", ""CARD"", ""COD"""
# order_status	Literal	"""pending"", ""shipped"", ""delivered"", ""cancelled"""
# priority	Literal	1, 2, 3
# delivery_status	Literal	"""assigned"", ""in_transit"", ""delivered"" or None"

class OnlineOrder(BaseModel):
    order_id : int
    customer_name : str = Field(min_length=3)
    payment_method : Literal["UPI", "CARD", "COD"]
    order_status : Literal["Pending", "Shipped", "Delivered"] | None
    priority : Literal[1,2,3]
    delivery_status : Literal["Assigned", "In_Transit", "Delivered" ] | None

# Your tasks:
# 1. Create the OnlineOrder model.
# 2. Create one valid order.

order = OnlineOrder(order_id=123, customer_name="Chintu", payment_method="UPI", order_status="Shipped",priority=1, delivery_status="Assigned")
print(order)
# 3. Create one invalid order with an invalid payment method.

# 4. Use try-except to handle ValidationError.

try:
    order1 = OnlineOrder(order_id=23, customer_name="Ram", payment_method="UPI", 
                         order_status="Shipped",priority=1, delivery_status="Assigned")
    print(order1)

except ValidationError as e:
    print("Total error :", e.error_count())

    for error in e.errors():
        print("Error field", error['loc'])
        print("Error msg",error["msg"])
        print("Error type", error["type"])

# 5. Display the total number of validation errors and their readable messages.