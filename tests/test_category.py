from __future__ import annotations

import pytest

from src.category import Category


def test_category_has_private_products_and_add_product(sample_products):
    category = Category("Phones", "Smartphones", [sample_products[0]])

    assert "_Category__products" in category.__dict__
    assert "products" not in category.__dict__

    assert Category.category_count == 1
    assert Category.product_count == 1

    category.add_product(sample_products[1])

    assert Category.product_count == 2


def test_category_products_property_format(sample_products):
    category = Category("Misc", "Various", sample_products[:2])
    lines = category.products.splitlines(keepends=True)

    assert len(lines) == 2
    assert lines[0] == f"{sample_products[0]}\n"
    assert lines[1] == f"{sample_products[1]}\n"


def test_category_products_empty():
    category = Category("Empty", "No products", [])

    assert category.products == ""


def test_category_str_sums_total_quantity(sample_products):
    category = Category("Phones", "Smartphones", sample_products)
    total_qty = sum(product.quantity for product in sample_products)

    assert str(category) == f"Phones, количество продуктов: {total_qty} шт."


def test_category_add_product_type_check():
    category = Category("Phones", "Smartphones", [])

    with pytest.raises(TypeError):
        category.add_product("not a product")


def test_category_counters_multiple_categories(sample_products):
    Category("Phones", "Smartphones", sample_products[:2])
    Category("TV", "Televisions", sample_products[:1])

    assert Category.category_count == 2
    assert Category.product_count == 3


def test_category_middle_price(sample_products):
    category = Category("Phones", "Smartphones", sample_products)

    assert category.middle_price() == pytest.approx((10.50 + 99.99 + 30) / 3)


def test_category_middle_price_empty_category():
    category = Category("Empty", "No products", [])

    assert category.middle_price() == 0