from __future__ import annotations

from decimal import Decimal

from src.category import Category
from src.product import Product


def test_product_repr():
    p = Product("X", "d", Decimal("1.23"), 4)
    s = repr(p)
    assert "Product(" in s
    assert "name='X'" in s
    assert "price=1.23" in s
    assert "qty=4" in s


def test_category_repr():
    items = [Product("X", "d", 1, 1), Product("Y", "d", 2, 2)]
    c = Category("Phones", "desc", items)
    s = repr(c)
    assert "Category(" in s
    assert "name='Phones'" in s
    assert "products=2" in s
