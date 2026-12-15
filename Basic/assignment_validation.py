from pydantic import BaseModel, ConfigDict

class Order(BaseModel):

    model_config = ConfigDict(validate_assignment=True)

    order_id: int
    quantity: int

order = Order(order_id=101, quantity=5)

order.quantity = "hello"