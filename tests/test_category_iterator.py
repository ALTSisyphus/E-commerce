from __future__ import annotations

from decimal import Decimal

import pytest

from src.category import Category
from src.product import LawnGrass, Product, Smartphone


def test_smartphone_init_has_extra_attributes():
    phone = Smartphone(
        "Samsung",
        "Flagship",
        100_000,
        2,
        95.5,
        "S23",
        256,
        "Black",
    )

    assert isinstance(phone, Product)
    assert phone.name == "Samsung"
    assert phone.price == Decimal("100000")
    assert phone.quantity == 2
    assert phone.efficiency == 95.5
    assert phone.model == "S23"
    assert phone.memory == 256
    assert phone.color == "Black"


def test_lawn_grass_init_has_extra_attributes():
    grass = LawnGrass(
        "Grass",
        "For lawn",
        500,
        10,
        "Russia",
        "7 days",
        "Green",
    )

    assert isinstance(grass, Product)
    assert grass.price == Decimal("500")
    assert grass.country == "Russia"
    assert grass.germination_period == "7 days"
    assert grass.color == "Green"


def test_add_allows_only_same_product_class():
    phone1 = Smartphone("A", "d", 100, 2, 1.0, "M", 64, "c")
    phone2 = Smartphone("B", "d", 200, 1, 2.0, "M2", 128, "c")

    assert phone1 + phone2 == Decimal("400")

    grass = LawnGrass("G", "d", 10, 1, "RU", "7d", "Green")

    with pytest.raises(TypeError):
        _ = phone1 + grass

    base_product = Product("P", "d", 10, 1)

    with pytest.raises(TypeError):
        _ = base_product + phone1


def test_category_add_product_accepts_subclasses():
    category = Category("Phones", "Smartphones", [])
    phone = Smartphone("A", "d", 100, 1, 1.0, "M", 64, "c")

    category.add_product(phone)

    assert Category.product_count == 1
