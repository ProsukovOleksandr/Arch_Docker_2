
from core.usecases.create_order import CreateOrder
from core.usecases.get_order import GetOrder

from adapters.db.postgres_repository import PostgresOrderRepository
from adapters.file.csv_repository import CsvOrderRepository

from config.settings import settings


def create_repository():
    adapter = settings.REPO_ADAPTER

    if adapter == "db":
        return PostgresOrderRepository()

    elif adapter == "file":
        return CsvOrderRepository(settings.CSV_PATH)

    else:
        raise ValueError(
            f"Unknown repository adapter: {adapter}"
        )


def get_use_cases():
    repository = create_repository()

    return (
        CreateOrder(repository),
        GetOrder(repository)
    )
