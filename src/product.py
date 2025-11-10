from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Any


@dataclass
class Product:
    """
    Сущность товара.

    name: str — название
    description: str — описание
    price: Decimal — цена (с копейками)
    quantity: int — количество в наличии (шт.)
    """

    name: str
    description: str
    price: Decimal
    quantity: int

    def __init__(
        self,
        name: str,
        description: str,
        price: Any,
        quantity: int,
    ) -> None:
        self.name = name
        self.description = description
        self.price = Decimal(str(price))
        self.quantity = int(quantity)

    def __repr__(self) -> str:
        return "Product(name={!r}, price={}, qty={})".format(
            self.name,
            self.price,
            self.quantity,
        )
