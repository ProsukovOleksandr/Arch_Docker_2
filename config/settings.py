
import os


class Settings:
    PORT = int(os.getenv("PORT", "8081"))
    REPO_ADAPTER = os.getenv("REPO_ADAPTER", "db").lower()

    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = int(os.getenv("DB_PORT", "5432"))
    DB_NAME = os.getenv("DB_NAME", "orders")
    DB_USER = os.getenv("DB_USER", "orders")
    DB_PASS = os.getenv("DB_PASS", "orders")

    CSV_PATH = os.getenv("CSV_PATH", "data/orders.csv")


settings = Settings()
