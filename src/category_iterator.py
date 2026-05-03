from __future__ import annotations

from typing import Iterator

from .category import Category
from .product import Product


class CategoryProductsIterator(Iterator[Product]):
    """Итератор по товарам категории."""

    def __init__(self, category: Category) -> None:
        self._products = category._iter_products()
        self._index = 0

    def __iter__(self) -> "CategoryProductsIterator":
        return self

    def __next__(self) -> Product:
        if self._index >= len(self._products):
            raise StopIteration

        item = self._products[self._index]
        self._index += 1

        return item
