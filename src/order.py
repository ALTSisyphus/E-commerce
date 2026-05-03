from __future__ import annotations

from decimal import Decimal

from .base import BaseNamedEntity
from .product import Product


class Order(BaseNamedEntity):
    """Класс заказа.

    В одном заказе может быть только один товар.
    """

    def __init__(self, product: Product, quantity: int) -> None:
        if not isinstance(product, Product):
            raise TypeError("В заказе может быть указан только товар")

        quantity = int(quantity)

        if quantity <= 0:
            raise ValueError("Количество в заказе должно быть положительным")

        self.product = product
        self.quantity = quantity
        self.name = product.name
        self.description = product.description
        self.total_cost: Decimal = product.price * quantity

    def __repr__(self) -> str:
        """Вернуть техническое представление заказа."""

        return "Order(product={!r}, quantity={}, total_cost={})".format(
            self.product.name,
            self.quantity,
            self.total_cost,
        )

    def __str__(self) -> str:
        """Вернуть строковое представление заказа."""

        return (
            f"Заказ: {self.product.name}, количество: {self.quantity} шт., "
            f"итоговая стоимость: {self.total_cost} руб."
        )
