
from abc import ABC, abstractmethod
from typing import Optional
from uuid import UUID

from core.domain.order import Order


class OrderRepository(ABC):

    @abstractmethod
    def create(self, order: Order) -> UUID:
        pass

    @abstractmethod
    def get_by_id(self, order_id: UUID) -> Optional[Order]:
        pass
