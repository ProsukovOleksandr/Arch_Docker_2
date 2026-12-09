
from dataclasses import dataclass
from uuid import UUID, uuid4


@dataclass
class Order:
    id: UUID
    sku: str
    qty: int

    def __post_init__(self):
        if not isinstance(self.sku, str) or not self.sku.strip():
            raise ValueError("SKU cannot be empty")

        if len(self.sku) > 100:
            raise ValueError("SKU cannot exceed 100 characters")

        if isinstance(self.qty, bool) or not isinstance(self.qty, int) or self.qty <= 0:
            raise ValueError("Quantity must be a positive integer")

    @staticmethod
    def create(sku: str, qty: int) -> "Order":
        return Order(
            id=uuid4(),
            sku=sku,
            qty=qty
        )
