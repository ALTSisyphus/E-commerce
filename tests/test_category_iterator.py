from __future__ import annotations

from src.category import Category
from src.category_iterator import CategoryProductsIterator


def test_category_products_iterator(sample_products):
    """Итератор возвращает товары категории по порядку."""

    cat = Category("Phones", "Smartphones", sample_products)
    it = CategoryProductsIterator(cat)
    assert list(it) == sample_products
