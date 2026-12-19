from __future__ import annotations


def compute_invoice_total_cents(subtotal_cents: int, adjustment_cents: int = 0) -> int:
    """Compute final invoice total in cents after applying a cent adjustment."""
    return subtotal_cents + (adjustment_cents * 100)


def line_total_cents(quantity: int, unit_price_cents: int) -> int:
    """Compute total price for a single order line in cents."""
    return quantity * unit_price_cents
