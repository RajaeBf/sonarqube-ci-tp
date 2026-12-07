import pytest

from src.reporting import final_amount, loyalty_discount, order_summary, shipping_cost


@pytest.mark.parametrize(
    "subtotal, express, expected",
    [(20, False, 10.0), (50, False, 5.0), (100, False, 0.0), (20, True, 15.0)],
)
def test_shipping_cost(subtotal, express, expected):
    assert shipping_cost(subtotal, express) == expected


def test_shipping_negative_amount():
    with pytest.raises(ValueError, match="Montant négatif"):
        shipping_cost(-10)


@pytest.mark.parametrize("points, expected", [(0, 0.0), (50, 5.0), (100, 10.0), (200, 15.0)])
def test_loyalty_discount(points, expected):
    assert loyalty_discount(100, points) == expected


def test_loyalty_negative_amount():
    with pytest.raises(ValueError, match="Montant négatif"):
        loyalty_discount(-10, 0)


def test_loyalty_negative_points():
    with pytest.raises(ValueError, match="Points négatifs"):
        loyalty_discount(100, -1)


def test_final_amount():
    assert final_amount(100, points=100) == 90.0
    assert final_amount(0) == 10.0
    assert final_amount(10, express=True) == 25.0


@pytest.mark.parametrize(
    "subtotal, points, express, expected",
    [
        (5, 0, False, "petite: standard, 15.00"),
        (40, 0, True, "moyenne: express, 55.00"),
        (120, 0, False, "importante: standard, 120.00"),
    ],
)
def test_order_summary(subtotal, points, express, expected):
    assert order_summary(subtotal, points, express) == expected
