from __future__ import annotations

from typing import List

from .product import Product


class Category:
    """
    Категория товаров.

    Экземпляр:
      - name: str
      - description: str
      - products: List[Product]

    Атрибуты класса:
      - category_count: количество категорий
      - product_count: суммарное число продуктов
    """

    category_count: int = 0
    product_count: int = 0

    def __init__(
        self,
        name: str,
        description: str,
        products: List[Product],
    ) -> None:
        self.name = name
        self.description = description
        self.products: List[Product] = list(products)

        Category.category_count += 1
        Category.product_count += len(self.products)

    def __repr__(self) -> str:
        return "Category(name={!r}, products={})".format(
            self.name,
            len(self.products),
        )
