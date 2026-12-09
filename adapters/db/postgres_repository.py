
import os
import psycopg
from uuid import UUID

from core.domain.order import Order
from core.ports.order_repository import OrderRepository


class PostgresOrderRepository(OrderRepository):

    def __init__(self):
        self.connection_params = {
            "host": os.getenv("DB_HOST", "localhost"),
            "port": int(os.getenv("DB_PORT", "5432")),
            "dbname": os.getenv("DB_NAME", "orders"),
            "user": os.getenv("DB_USER", "orders"),
            "password": os.getenv("DB_PASS", "orders"),
        }

        self._initialize_table()

    def _connect(self):
        return psycopg.connect(**self.connection_params)

    def _initialize_table(self):
        with self._connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS orders (
                        id UUID PRIMARY KEY,
                        sku VARCHAR(100) NOT NULL,
                        qty INTEGER NOT NULL CHECK (qty > 0)
                    )
                """)

    def create(self, order: Order) -> UUID:
        with self._connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO orders (id, sku, qty)
                    VALUES (%s, %s, %s)
                    """,
                    (str(order.id), order.sku, order.qty)
                )

        return order.id

    def get_by_id(self, order_id: UUID):
        with self._connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT id, sku, qty
                    FROM orders
                    WHERE id = %s
                    """,
                    (str(order_id),)
                )

                row = cursor.fetchone()

        if row is None:
            return None

        return Order(
            id=row[0],
            sku=row[1],
            qty=row[2]
        )
