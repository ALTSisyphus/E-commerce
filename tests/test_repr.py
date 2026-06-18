from __future__ import annotations

from decimal import Decimal

from src.category import Category
from src.product import Product


def test_product_repr():
    product = Product("X", "d", Decimal("1.23"), 4)

    result = repr(product)

    assert "Product(" in result
    assert "name='X'" in result
    assert "price=1.23" in result
    assert "qty=4" in result


def test_category_repr():
    products = [
        Product("X", "d", 1, 1),
        Product("Y", "d", 2, 2),
    ]
    category = Category("Phones", "desc", products)

    result = repr(category)

    assert "Category(" in result
    assert "name='Phones'" in result
    assert "products=2" in result
