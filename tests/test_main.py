import builtins
from decimal import Decimal

import pytest

from main import Category, Product


@pytest.fixture(autouse=True)
def reset_counters():
    Category.category_count = 0
    Category.product_count = 0
    yield
    Category.category_count = 0
    Category.product_count = 0


def make_sample_products():
    return [
        Product("P1", "Desc1", 100, 10),
        Product("P2", "Desc2", 200, 20),
        Product("P3", "Desc3", 300, 30),
    ]


def test_category_private_products_and_add_product():
    p1, p2, *_ = make_sample_products()
    cat = Category("Phones", "Smartphones", [p1])
    assert "_Category__products" in cat.__dict__
    assert "products" not in cat.__dict__
    assert Category.product_count == 1
    assert len(cat._Category__products) == 1
    cat.add_product(p2)
    assert len(cat._Category__products) == 2
    assert Category.product_count == 2


def test_category_products_property_format():
    products = make_sample_products()
    cat = Category("Misc", "Various", products)
    products_str = cat.products
    lines = products_str.splitlines(keepends=True)
    assert len(lines) == len(products)
    for product, line in zip(products, lines):
        expected = (
            f"{product.name}, {product.price} руб. Остаток: "
            f"{product.quantity} шт.\n"
        )
        assert line == expected


def test_category_counters_multiple_categories():
    p1, p2, p3 = make_sample_products()
    cat1 = Category("Phones", "Smartphones", [p1, p2])
    cat2 = Category("TV", "Televisions", [p3])
    assert Category.category_count == 2
    assert Category.product_count == 3
    extra = Product("P4", "Extra", 400, 40)
    cat1.add_product(extra)
    assert Category.product_count == 4


def test_category_products_empty():
    cat = Category("Empty", "No products", [])
    assert cat.products == ""


def test_product_price_private_and_getter():
    p = Product("Name", "Desc", 123.45, 5)
    assert "_Product__price" in p.__dict__
    with pytest.raises(AttributeError):
        _ = p.__price
    assert p.price == Decimal("123.45")


def test_product_price_setter_positive_increase(monkeypatch):
    p = Product("Name", "Desc", 100, 1)
    monkeypatch.setattr(builtins, "input", lambda _="": "y")
    p.price = 150
    assert p.price == Decimal("150")


def test_product_price_setter_negative_and_zero(capsys, monkeypatch):
    p = Product("Name", "Desc", 100, 1)
    monkeypatch.setattr(builtins, "input", lambda _="": "y")
    p.price = 0
    out = capsys.readouterr().out
    assert "Цена не должна быть нулевая или отрицательная" in out
    assert p.price == Decimal("100")
    p.price = -10
    out = capsys.readouterr().out
    assert "Цена не должна быть нулевая или отрицательная" in out
    assert p.price == Decimal("100")


def test_product_price_setter_decrease_confirm_yes(monkeypatch):
    p = Product("Name", "Desc", 100, 1)
    monkeypatch.setattr(builtins, "input", lambda _="": "y")
    p.price = 80
    assert p.price == Decimal("80")


def test_product_price_setter_decrease_confirm_no(monkeypatch):
    p = Product("Name", "Desc", 100, 1)
    monkeypatch.setattr(builtins, "input", lambda _="": "n")
    p.price = 80
    assert p.price == Decimal("100")


def test_new_product_creates_instance():
    data = {
        "name": "New",
        "description": "Some desc",
        "price": 50.5,
        "quantity": 3,
    }
    new = Product.new_product(data)
    assert isinstance(new, Product)
    assert new.name == "New"
    assert new.description == "Some desc"
    assert new.price == Decimal("50.5")
    assert new.quantity == 3


def test_new_product_merges_with_existing_and_keeps_max_price(monkeypatch):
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
