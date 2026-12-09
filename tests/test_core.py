
import pytest
from uuid import UUID
from unittest.mock import Mock
from core.domain.order import Order


def test_create_valid_order():
    order = Order.create("ABC", 2)

    assert order.sku == "ABC"
    assert order.qty == 2
    assert isinstance(order.id, UUID)


def test_empty_sku():
    with pytest.raises(ValueError):
        Order.create("", 2)


def test_zero_quantity():
    with pytest.raises(ValueError):
        Order.create("ABC", 0)


def test_negative_quantity():
    with pytest.raises(ValueError):
        Order.create("ABC", -5)


def test_non_integer_quantity():
    with pytest.raises(ValueError):
        Order.create("ABC", 2.5)


from core.usecases.create_order import CreateOrder
from core.usecases.get_order import GetOrder
from core.ports.order_repository import OrderRepository


def test_create_order_use_case():
    repository = Mock(spec=OrderRepository)
    use_case = CreateOrder(repository)

    order_id = use_case.execute("ABC", 2)

    assert order_id is not None
    repository.create.assert_called_once()

    saved_order = repository.create.call_args[0][0]
    assert saved_order.sku == "ABC"
    assert saved_order.qty == 2


def test_get_order_use_case():
    repository = Mock(spec=OrderRepository)
    expected_order = Order.create("XYZ", 3)

    repository.get_by_id.return_value = expected_order

    use_case = GetOrder(repository)
    result = use_case.execute(expected_order.id)

    assert result == expected_order
    repository.get_by_id.assert_called_once_with(expected_order.id)


def test_get_missing_order():
    repository = Mock(spec=OrderRepository)
    repository.get_by_id.return_value = None

    use_case = GetOrder(repository)
    result = use_case.execute(UUID("00000000-0000-0000-0000-000000000001"))

    assert result is None
