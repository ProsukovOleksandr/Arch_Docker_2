
import csv
import os
from pathlib import Path
from uuid import UUID
from threading import Lock

from core.domain.order import Order
from core.ports.order_repository import OrderRepository


class CsvOrderRepository(OrderRepository):

    def __init__(self, file_path=None):
        self.file_path = Path(
            file_path or os.getenv("CSV_PATH", "data/orders.csv")
        )
        self.lock = Lock()

        self.file_path.parent.mkdir(parents=True, exist_ok=True)

        if not self.file_path.exists():
            with self.file_path.open(
                "w", newline="", encoding="utf-8"
            ) as file:
                writer = csv.writer(file)
                writer.writerow(["id", "sku", "qty"])

    def create(self, order: Order) -> UUID:
        with self.lock:
            with self.file_path.open(
                "a", newline="", encoding="utf-8"
            ) as file:
                writer = csv.writer(file)
                writer.writerow([
                    str(order.id),
                    order.sku,
                    order.qty
                ])

        return order.id

    def get_by_id(self, order_id: UUID):
        with self.lock:
            with self.file_path.open(
                "r", newline="", encoding="utf-8"
            ) as file:
                reader = csv.DictReader(file)

                for row in reader:
                    if row["id"] == str(order_id):
                        return Order(
                            id=UUID(row["id"]),
                            sku=row["sku"],
                            qty=int(row["qty"])
                        )

        return None
