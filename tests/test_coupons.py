from datetime import date

import pytest

from demo_app.coupons import Coupon, apply_coupon_cents


def test_apply_coupon_valid():
    coupon = Coupon(code="SAVE20", percent_off=20, expires_on=date(2027, 1, 1), uses_remaining=5)
    assert apply_coupon_cents(1000, coupon, today=date(2026, 12, 20)) == 800


def test_apply_coupon_expired_raises():
    coupon = Coupon(code="OLD10", percent_off=10, expires_on=date(2025, 1, 1), uses_remaining=2)
    with pytest.raises(ValueError, match="expired"):
        apply_coupon_cents(1000, coupon, today=date(2026, 12, 20))


def test_apply_coupon_exhausted_raises():
    coupon = Coupon(code="EMPTY", percent_off=15, expires_on=date(2027, 1, 1), uses_remaining=0)
    with pytest.raises(ValueError, match="no uses remaining"):
        apply_coupon_cents(1000, coupon, today=date(2026, 12, 20))
