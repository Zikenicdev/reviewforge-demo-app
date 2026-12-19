import pytest

from demo_app.models import OrderItem
from demo_app.pricing import calculate_subtotal_cents


def test_calculate_subtotal_cents():
    items = [OrderItem("SKU-1", 2, 1500), OrderItem("SKU-2", 1, 500)]
    assert calculate_subtotal_cents(items) == 3500


def test_negative_quantity_raises():
    with pytest.raises(ValueError):
        calculate_subtotal_cents([OrderItem("SKU-1", -1, 500)])
