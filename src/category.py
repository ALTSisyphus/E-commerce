from __future__ import annotations

from typing import Iterable, List, Optional

from .product import Product


class Category:
    """Категория товаров."""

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
        """
        Можно добавлять только Product или его наследников.
        Проверка через isinstance().
        """
        if not isinstance(product, Product):
            raise TypeError("Можно добавлять в категорию только объекты Product")

        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        return "".join(f"{product}\n" for product in self.__products)

    def _iter_products(self) -> List[Product]:
        return self.__products

    def __repr__(self) -> str:
        return "Category(name={!r}, products={})".format(
            self.name,
            len(self.__products),
        )

    def __str__(self) -> str:
        total_qty = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_qty} шт."
