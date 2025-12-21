from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Any, Dict, Iterable, Optional


@dataclass
class Product:
    """Товар интернет-магазина."""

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
        self.name = name
        self.description = description
        self.__price = Decimal(str(price))
        self.quantity = int(quantity)

    @property
    def price(self) -> Decimal:
        return self.__price

    @price.setter
    def price(self, new_price: Any) -> None:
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

        return cls(name=name, description=description, price=price, quantity=quantity)

    def __repr__(self) -> str:
        return "Product(name={!r}, price={}, qty={})".format(
            self.name,
            self.price,
            self.quantity,
        )

    def __str__(self) -> str:
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: Any) -> Decimal:
        """
        Складывать можно только товары ОДНОГО И ТОГО ЖЕ класса.
        Проверка через type().
        """
        if not isinstance(other, Product):
            return NotImplemented

        if type(self) is not type(other):
            raise TypeError("Можно складывать только товары одного класса")

        return self.price * self.quantity + other.price * other.quantity


class Smartphone(Product):
    """Смартфон (наследник Product)."""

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
            name=name, description=description, price=price, quantity=quantity
        )
        self.efficiency = float(efficiency)
        self.model = model
        self.memory = int(memory)
        self.color = color


class LawnGrass(Product):
    """Трава газонная (наследник Product)."""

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
            name=name, description=description, price=price, quantity=quantity
        )
        self.country = country
        self.germination_period = germination_period
        self.color = color
