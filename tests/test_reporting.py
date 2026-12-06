
import pytest

from src.reporting import (
    shipping_cost,
    loyalty_discount,
    final_amount,
    order_summary,
)


# =========================
# Tests shipping_cost
# =========================

@pytest.mark.parametrize(
    "subtotal, express, expected",
    [
        (20, False, 10.0),
        (49, False, 10.0),
        (50, False, 5.0),
        (60, False, 5.0),
        (99, False, 5.0),
        (100, False, 0.0),
        (120, False, 0.0),
        (20, True, 15.0),
        (120, True, 15.0),
    ],
)
def test_shipping_cost(subtotal, express, expected):
    assert shipping_cost(subtotal, express) == expected


def test_shipping_negative_amount():
    with pytest.raises(ValueError):
        shipping_cost(-10)


# =========================
# Tests loyalty_discount
# =========================

@pytest.mark.parametrize(
    "points, expected",
    [
        (0, 0.0),
        (49, 0.0),
        (50, 5.0),
        (99, 5.0),
        (100, 10.0),
        (199, 10.0),
        (200, 15.0),
        (250, 15.0),
    ],
)
def test_loyalty_discount(points, expected):
    assert loyalty_discount(100, points) == expected


def test_loyalty_negative_amount():
    with pytest.raises(ValueError):
        loyalty_discount(-10, 0)


def test_loyalty_negative_points():
    with pytest.raises(ValueError):
        loyalty_discount(100, -1)


# =========================
# Tests final_amount
# =========================

def test_final_amount():
    assert final_amount(100, points=100) == 90.0
    assert final_amount(0) == 10.0
    assert final_amount(10, express=True) == 25.0


def test_final_amount_without_discount():
    assert final_amount(40, points=0) == 50.0


def test_final_amount_with_max_discount():
    assert final_amount(100, points=200) == 85.0


def test_final_amount_zero_subtotal_negative_points():
    # La fonction actuelle ne vérifie pas les points
    # lorsque subtotal == 0
    assert final_amount(0, points=-1) == 10.0


# =========================
# Tests order_summary
# =========================

@pytest.mark.parametrize(
    "subtotal, points, express, category",
    [
        (5, 0, False, "petite"),
        (14, 0, False, "petite"),
        (40, 0, True, "moyenne"),
        (120, 0, False, "importante"),
        (20, 0, True, "moyenne"),
        (100, 200, False, "moyenne"),
    ],
)
def test_order_summary(subtotal, points, express, category):
    result = order_summary(subtotal, points, express)
    assert category in result


def test_order_summary_express_label():
    result = order_summary(20, 0, True)
    assert "express" in result


def test_order_summary_standard_label():
    result = order_summary(20, 0, False)
    assert "standard" in result
