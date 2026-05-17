from __future__ import annotations

from typing import Iterable, List, Optional

from .base import BaseNamedEntity
from .product import Product


class Category(BaseNamedEntity):
    """Класс категории товаров."""

    category_count: int = 0
    product_count: int = 0

    def __init__(
        self,
        name: str,
        description: str,
        products: Optional[Iterable[Product]] = None,
    ) -> None:
        self.name = name
        self.description = description
        self.__products: List[Product] = []

        Category.category_count += 1

        if products:
            for product in products:
                self.add_product(product)

    def add_product(self, product: Product) -> None:
        """Добавить товар в категорию."""

        if not isinstance(product, Product):
            raise TypeError("Можно добавлять в категорию только объекты Product")

        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """Вернуть список товаров строкой."""

        return "".join(f"{product}\n" for product in self.__products)

    def _iter_products(self) -> List[Product]:
        """Вернуть список товаров для итератора."""

        return self.__products

    def __repr__(self) -> str:
        """Вернуть техническое представление категории."""

        return "Category(name={!r}, products={})".format(
            self.name,
            len(self.__products),
        )

    def middle_price(self) -> float:
        """Вернуть средний ценник товаров категории.

        Если товаров в категории нет, вернуть 0.
        """

        try:
            return float(
                sum(product.price for product in self.__products)
                / len(self.__products)
            )
        except ZeroDivisionError:
            return 0

    def __str__(self) -> str:
        """Вернуть строковое представление категории."""

        total_qty = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_qty} шт."