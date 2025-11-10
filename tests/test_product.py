from __future__ import annotations

from decimal import Decimal

from src.product import Product


def test_product_init_types_and_values():
    item = Product("Name", "Desc", 12.34, 5)

    assert item.name == "Name"
    assert item.description == "Desc"
    assert isinstance(item.price, Decimal)
    assert item.price == Decimal("12.34")
    assert item.quantity == 5
