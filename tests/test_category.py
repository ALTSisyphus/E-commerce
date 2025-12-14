from __future__ import annotations

import pytest

from src.category import Category


def test_category_has_private_products_and_add_product(sample_products):
    """Категория хранит товары в приватном списке и увеличивает счётчик."""

    cat = Category("Phones", "Smartphones", [sample_products[0]])
    assert "_Category__products" in cat.__dict__
    assert "products" not in cat.__dict__

    assert Category.category_count == 1
    assert Category.product_count == 1

    cat.add_product(sample_products[1])
    assert Category.product_count == 2


def test_category_products_property_format(sample_products):
    """Геттер products возвращает многострочное строковое представление."""

    cat = Category("Misc", "Various", sample_products[:2])
    lines = cat.products.splitlines(keepends=True)

    assert len(lines) == 2
    assert lines[0] == f"{sample_products[0]}\n"
    assert lines[1] == f"{sample_products[1]}\n"


def test_category_products_empty():
    """Пустая категория возвращает пустую строку."""

    cat = Category("Empty", "No products", [])
    assert cat.products == ""


def test_category_str_sums_total_quantity(sample_products):
    """__str__ категории суммирует количество товара по всем продуктам."""

    cat = Category("Phones", "Smartphones", sample_products)
    total_qty = sum(p.quantity for p in sample_products)
    assert str(cat) == f"Phones, количество продуктов: {total_qty} шт."


def test_category_add_product_type_check():
    """В категорию нельзя добавить произвольный объект."""

    cat = Category("Phones", "Smartphones", [])
    with pytest.raises(TypeError):
        cat.add_product("not a product")  # type: ignore[arg-type]


def test_category_counters_multiple_categories(sample_products):
    """Счётчики категорий и товаров считаются корректно."""

    Category("Phones", "Smartphones", sample_products[:2])
    Category("TV", "Televisions", sample_products[:1])

    assert Category.category_count == 2
    assert Category.product_count == 3
