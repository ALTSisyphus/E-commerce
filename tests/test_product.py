from __future__ import annotations

import builtins
from decimal import Decimal

import pytest

from src.product import Product


def test_product_init_types_and_values():
    """При инициализации цена приводится к Decimal, а количество - к int."""

    item = Product("Name", "Desc", 12.34, 5)

    assert item.name == "Name"
    assert item.description == "Desc"
    assert isinstance(item.price, Decimal)
    assert item.price == Decimal("12.34")
    assert item.quantity == 5


def test_product_price_private_attribute():
    """Цена хранится в приватном атрибуте и читается через property."""

    p = Product("Name", "Desc", 123.45, 5)
    assert "_Product__price" in p.__dict__
    with pytest.raises(AttributeError):
        _ = p.__price  # type: ignore[attr-defined]
    assert p.price == Decimal("123.45")


def test_product_price_setter_negative_and_zero(capsys):
    """Нулевую и отрицательную цену установить нельзя."""

    p = Product("Name", "Desc", 100, 1)
    p.price = 0
    out = capsys.readouterr().out
    assert "Цена не должна быть нулевая или отрицательная" in out
    assert p.price == Decimal("100")

    p.price = -10
    out = capsys.readouterr().out
    assert "Цена не должна быть нулевая или отрицательная" in out
    assert p.price == Decimal("100")


def test_product_price_setter_decrease_confirm_yes(monkeypatch):
    """Понижение цены применяется только после подтверждения."""

    p = Product("Name", "Desc", 100, 1)
    monkeypatch.setattr(builtins, "input", lambda _="": "y")
    p.price = 80
    assert p.price == Decimal("80")


def test_product_price_setter_decrease_confirm_no(monkeypatch):
    """Если подтверждение не дано, цена не меняется."""

    p = Product("Name", "Desc", 100, 1)
    monkeypatch.setattr(builtins, "input", lambda _="": "n")
    p.price = 80
    assert p.price == Decimal("100")


def test_product_new_product_merges_with_existing_and_keeps_max_price(monkeypatch):
    """new_product с existing_products объединяет количество и выбирает max цену."""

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
    """__str__ возвращает строку вида: 'Название, X руб. Остаток: Y шт.'"""

    p = Product("X", "d", 80, 15)
    assert str(p) == "X, 80 руб. Остаток: 15 шт."


def test_product_add_returns_total_stock_value():
    """__add__ возвращает сумму цены*количество для двух товаров."""

    a = Product("A", "d", 100, 10)
    b = Product("B", "d", 200, 2)
    assert a + b == Decimal("1400")


def test_product_add_invalid_type():
    """Сложение с другим типом корректно возвращает NotImplemented."""

    p = Product("A", "d", 100, 1)
    assert (p.__add__("x")) is NotImplemented
