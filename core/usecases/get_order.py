
from uuid import UUID
from typing import Optional

from core.domain.order import Order
from core.ports.order_repository import OrderRepository


class GetOrder:

    def __init__(self, repository: OrderRepository):
        self.repository = repository

    def execute(self, order_id: UUID) -> Optional[Order]:
        return self.repository.get_by_id(order_id)
