from __future__ import annotations

from src.category import Category
from src.product import Product


def test_category_init(sample_products):
    cat = Category("Phones", "Smartphones", sample_products)

    assert cat.name == "Phones"
    assert cat.description == "Smartphones"
    assert len(cat.products) == 3
    assert all(isinstance(p, Product) for p in cat.products)


def test_category_counters_count_products(sample_products):
    Category("Phones", "Smartphones", sample_products)
    Category("TV", "Televisions", sample_products[:1])

    assert Category.category_count == 2
    assert Category.product_count == 4


def test_category_counters_isolated():
    Category("Misc", "Various", [])

    assert Category.category_count == 1
    assert Category.product_count == 0
