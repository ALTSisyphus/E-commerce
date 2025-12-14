from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Any, Dict, Iterable, Optional


@dataclass
class Product:
    """Товар интернет-магазина.

    Attributes:
        name: Название товара.
        description: Описание товара.
        quantity: Количество товара в наличии (шт.).

    Note:
        Цена хранится в приватном атрибуте ``__price`` и доступна через
        ``property price``.
    """

    name: str
    description: str
    quantity: int

    # Приватный атрибут, создаётся в __init__.
    __price: Decimal

    def __init__(
        self,
        name: str,
        description: str,
        price: Any,
        quantity: int,
    ) -> None:
        """Создать товар.

        Args:
            name: Название товара.
            description: Описание.
            price: Цена (любое значение, приводимое к Decimal).
            quantity: Количество в наличии.

        Important:
            В рамках проекта допускается создание товара с нулевой ценой
            (например, для тестов/плейсхолдеров). Валидация нулевой/отрицательной
            цены применяется в сеттере ``price``.
        """

        self.name = name
        self.description = description
        self.__price = Decimal(str(price))
        self.quantity = int(quantity)

    @property
    def price(self) -> Decimal:
        """Цена товара."""

        return self.__price

    @price.setter
    def price(self, new_price: Any) -> None:
        """Установить новую цену.

        Правила:
        - нулевая/отрицательная цена запрещена;
        - при понижении цены требуется подтверждение пользователя.

        Args:
            new_price: Новая цена.
        """

        candidate = Decimal(str(new_price))

        if candidate <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return

        if candidate < self.__price:
            answer = input("Цена понижается. Согласны? (y/n)")
            if answer.strip().lower() != "y":
                return

        self.__price = candidate

    @classmethod
    def new_product(
        cls,
        data: Dict[str, Any],
        existing_products: Optional[Iterable["Product"]] = None,
    ) -> "Product":
        """Создать новый товар по словарю.

        Если передан ``existing_products``, то при совпадении ``name``:
        - количество суммируется,
        - цена выбирается максимальная,
        - возвращается уже существующий объект.

        Args:
            data: Словарь с ключами: ``name``, ``description``, ``price``,
                ``quantity``.
            existing_products: Итерируемая коллекция уже созданных товаров.

        Returns:
            Созданный (или найденный и обновлённый) экземпляр Product.
        """

        name = data["name"]
        description = data["description"]
        price = data["price"]
        quantity = int(data["quantity"])

        if existing_products:
            for product in existing_products:
                if product.name == name:
                    product.quantity += quantity
                    new_price = Decimal(str(price))
                    if new_price > product.price:
                        # повышение цены сеттером подтверждения не требует
                        product.price = new_price
                    return product

        return cls(name=name, description=description, price=price, quantity=quantity)

    def __repr__(self) -> str:
        """Техническое строковое представление товара."""

        return "Product(name={!r}, price={}, qty={})".format(
            self.name,
            self.price,
            self.quantity,
        )

    def __str__(self) -> str:
        """Пользовательское строковое представление.

        Формат:
            ``Название продукта, X руб. Остаток: Y шт.``
        """

        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: Any) -> Decimal:
        """Сложение двух товаров как суммарная стоимость остатков.

        Возвращает:
            ``self.price * self.quantity + other.price * other.quantity``

        Raises:
            TypeError: если второй операнд не является Product.
        """

        if not isinstance(other, Product):
            return NotImplemented

        return self.price * self.quantity + other.price * other.quantity
