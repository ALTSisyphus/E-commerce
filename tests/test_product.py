from __future__ import annotations

import builtins
from decimal import Decimal

import pytest

from src.product import Product


def test_product_init_types_and_values():
    item = Product("Name", "Desc", 12.34, 5)

    assert item.name == "Name"
    assert item.description == "Desc"
    assert isinstance(item.price, Decimal)
    assert item.price == Decimal("12.34")
    assert item.quantity == 5


def test_product_price_private_attribute():
    product = Product("Name", "Desc", 123.45, 5)

    assert "_Product__price" in product.__dict__

    with pytest.raises(AttributeError):
        _ = product.__price

    assert product.price == Decimal("123.45")


def test_product_price_setter_negative_and_zero(capsys):
    product = Product("Name", "Desc", 100, 1)

    product.price = 0
    out = capsys.readouterr().out

    assert "Цена не должна быть нулевая или отрицательная" in out
    assert product.price == Decimal("100")

    product.price = -10
    out = capsys.readouterr().out

    assert "Цена не должна быть нулевая или отрицательная" in out
    assert product.price == Decimal("100")


def test_product_price_setter_decrease_confirm_yes(monkeypatch):
    product = Product("Name", "Desc", 100, 1)

    monkeypatch.setattr(builtins, "input", lambda _="": "y")

    product.price = 80

    assert product.price == Decimal("80")


def test_product_price_setter_decrease_confirm_no(monkeypatch):
    product = Product("Name", "Desc", 100, 1)

    monkeypatch.setattr(builtins, "input", lambda _="": "n")

    product.price = 80

    assert product.price == Decimal("100")


def test_product_new_product_creates_instance():
    data = {
        "name": "New",
        "description": "Some desc",
        "price": 50.5,
        "quantity": 3,
    }

    product = Product.new_product(data)

    assert isinstance(product, Product)
    assert product.name == "New"
    assert product.description == "Some desc"
    assert product.price == Decimal("50.5")
    assert product.quantity == 3


def test_product_new_product_merges_with_existing_and_keeps_max_price(monkeypatch):
    monkeypatch.setattr(builtins, "input", lambda _="": "y")

    existing = Product("Existing", "Old desc", 100, 5)
    products = [existing]

    data_lower_price = {
        "name": "Existing",
        "description": "New desc",
        "price": 80,
        "quantity": 2,
    }

    result = Product.new_product(data_lower_price, existing_products=products)

    assert result is existing
    assert existing.quantity == 7
    assert existing.price == Decimal("100")

    data_higher_price = {
        "name": "Existing",
        "description": "New desc",
        "price": 150,
        "quantity": 1,
    }

    result2 = Product.new_product(data_higher_price, existing_products=products)

    assert result2 is existing
    assert existing.quantity == 8
    assert existing.price == Decimal("150")


def test_product_str_format():
    product = Product("X", "d", 80, 15)

    assert str(product) == "X, 80 руб. Остаток: 15 шт."


def test_product_add_returns_total_stock_value():
    product1 = Product("A", "d", 100, 10)
    product2 = Product("B", "d", 200, 2)

    assert product1 + product2 == Decimal("1400")


def test_product_add_invalid_type():
    product = Product("A", "d", 100, 1)

    assert product.__add__("x") is NotImplemented


def test_product_init_zero_quantity_raises_value_error():
    with pytest.raises(
        ValueError,
        match="Товар с нулевым количеством не может быть добавлен",
    ):
        Product("Zero", "No stock", 100, 0)