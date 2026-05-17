from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Iterable, Optional

from .base import BaseProduct
from .mixins import CreationPrintMixin


class Product(CreationPrintMixin, BaseProduct):
    """Класс товара."""

    name: str
    description: str
    quantity: int
    __price: Decimal

    def __init__(
        self,
        name: str,
        description: str,
        price: Any,
        quantity: int,
    ) -> None:
        quantity = int(quantity)

        if quantity == 0:
            raise ValueError(
                "Товар с нулевым количеством не может быть добавлен"
            )

        self.name = name
        self.description = description
        self.__price = Decimal(str(price))
        self.quantity = quantity

        super().__init__(name, description, price, quantity)

    @property
    def price(self) -> Decimal:
        """Вернуть цену товара."""

        return self.__price

    @price.setter
    def price(self, new_price: Any) -> None:
        """Установить новую цену товара."""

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
        """Создать новый товар из словаря.

        Если товар с таким названием уже есть, количество складывается,
        а цена выбирается максимальная.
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
                        product.price = new_price

                    return product

        return cls(
            name=name,
            description=description,
            price=price,
            quantity=quantity,
        )

    def __repr__(self) -> str:
        """Вернуть техническое представление объекта."""

        return "{}(name={!r}, price={}, qty={})".format(
            self.__class__.__name__,
            self.name,
            self.price,
            self.quantity,
        )

    def __str__(self) -> str:
        """Вернуть строковое представление товара."""

        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: Any) -> Decimal:
        """Сложить стоимость остатков товаров одного класса."""

        if not isinstance(other, Product):
            return NotImplemented

        if type(self) is not type(other):
            raise TypeError("Можно складывать только товары одного класса")

        return self.price * self.quantity + other.price * other.quantity


class Smartphone(Product):
    """Класс смартфона."""

    def __init__(
        self,
        name: str,
        description: str,
        price: Any,
        quantity: int,
        efficiency: float,
        model: str,
        memory: int,
        color: str,
    ) -> None:
        super().__init__(
            name=name,
            description=description,
            price=price,
            quantity=quantity,
        )

        self.efficiency = float(efficiency)
        self.model = model
        self.memory = int(memory)
        self.color = color


class LawnGrass(Product):
    """Класс газонной травы."""

    def __init__(
        self,
        name: str,
        description: str,
        price: Any,
        quantity: int,
        country: str,
        germination_period: str,
        color: str,
    ) -> None:
        super().__init__(
            name=name,
            description=description,
            price=price,
            quantity=quantity,
        )

        self.country = country
        self.germination_period = germination_period
        self.color = color