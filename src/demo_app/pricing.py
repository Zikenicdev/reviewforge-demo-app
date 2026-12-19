from __future__ import annotations

from demo_app.models import OrderItem


def calculate_subtotal_cents(items: list[OrderItem]) -> int:
    total = 0
    for item in items:
        if item.quantity < 0:
            raise ValueError("Item quantity cannot be negative")
        if item.unit_price_cents < 0:
            raise ValueError("Unit price cannot be negative")
        total += item.quantity * item.unit_price_cents
    return total
