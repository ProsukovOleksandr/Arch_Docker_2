
from core.domain.order import Order
from core.ports.order_repository import OrderRepository


class CreateOrder:

    def __init__(self, repository: OrderRepository):
        self.repository = repository

    def execute(self, sku: str, qty: int):
        order = Order.create(sku, qty)
        return self.repository.create(order)

