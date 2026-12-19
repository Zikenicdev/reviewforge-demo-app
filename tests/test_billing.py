from demo_app.billing import compute_invoice_total_cents


def test_compute_invoice_total_cents_applies_adjustment_once():
    assert compute_invoice_total_cents(1000, adjustment_cents=250) == 1250
