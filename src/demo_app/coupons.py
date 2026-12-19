from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Coupon:
    code: str
    percent_off: int
    expires_on: date
    uses_remaining: int


def apply_coupon_cents(subtotal_cents: int, coupon: Coupon, *, today: date) -> int:
    """Apply a validated percentage coupon to a cent subtotal."""
    if subtotal_cents < 0:
        raise ValueError("Subtotal cannot be negative")
    if coupon.percent_off <= 0 or coupon.percent_off > 100:
        raise ValueError("Coupon percent_off must be between 1 and 100")
    if today > coupon.expires_on:
        raise ValueError(f"Coupon {coupon.code} has expired")
    if coupon.uses_remaining <= 0:
        raise ValueError(f"Coupon {coupon.code} has no uses remaining")

    discount_cents = (subtotal_cents * coupon.percent_off) // 100
    return max(0, subtotal_cents - discount_cents)
