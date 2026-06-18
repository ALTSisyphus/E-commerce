from __future__ import annotations

from decimal import Decimal

import pytest

from src.base import BaseNamedEntity, BaseProduct
from src.category import Category
from src.mixins import CreationPrintMixin
from src.order import Order
from src.product import LawnGrass, Product, Smartphone


def test_base_product_is_abstract():
    with pytest.raises(TypeError):
        BaseProduct()  # type: ignore[abstract]


def test_product_inherits_from_base_product_and_mixin():
    assert issubclass(Product, BaseProduct)
    assert issubclass(Product, CreationPrintMixin)
    assert Product.__mro__[1] is CreationPrintMixin


def test_smartphone_and_lawn_grass_inherit_only_from_product():
    assert Smartphone.__bases__ == (Product,)
    assert LawnGrass.__bases__ == (Product,)


def test_creation_mixin_prints_created_object(capsys):
    Product("Продукт1", "Описание продукта", 1200, 10)

    out = capsys.readouterr().out

    assert "Product(" in out
    assert "name='Продукт1'" in out
    assert "price=1200" in out
    assert "qty=10" in out


def test_creation_mixin_prints_subclass_name(capsys):
    Smartphone("Телефон", "Описание", 1000, 2, 90.0, "M1", 128, "Black")

    out = capsys.readouterr().out

    assert "Smartphone(" in out
    assert "name='Телефон'" in out


def test_order_uses_one_product_and_calculates_total_cost(capsys):
    product = Product("Товар", "Описание", 250, 8)
    capsys.readouterr()

    order = Order(product, 3)

    assert isinstance(order, BaseNamedEntity)
    assert order.product is product
    assert order.quantity == 3
    assert order.total_cost == Decimal("750")
    assert str(order) == (
        "Заказ: Товар, количество: 3 шт., "
        "итоговая стоимость: 750 руб."
    )


def test_order_validates_product_and_quantity():
    with pytest.raises(TypeError):
        Order("not a product", 1)  # type: ignore[arg-type]

    product = Product("Товар", "Описание", 250, 8)

    with pytest.raises(ValueError):
        Order(product, 0)


def test_category_and_order_have_common_abstract_parent():
    assert issubclass(Category, BaseNamedEntity)
    assert issubclass(Order, BaseNamedEntity)
