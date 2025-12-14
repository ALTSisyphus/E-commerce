from __future__ import annotations

from typing import Iterator

from .category import Category
from .product import Product


class CategoryProductsIterator(Iterator[Product]):
    """Итератор по товарам категории.

    Пример:
        >>> it = CategoryProductsIterator(category)
        >>> for product in it:
        ...     print(product)
    """

    def __init__(self, category: Category) -> None:
        """Создать итератор.

        Args:
            category: Экземпляр :class:`src.category.Category`.
        """

        self._products = category._iter_products()
        self._index = 0

    def __iter__(self) -> "CategoryProductsIterator":
        """Вернуть себя как итератор."""

        return self

    def __next__(self) -> Product:
        """Вернуть следующий товар категории.

        Raises:
            StopIteration: когда товары закончились.
        """

        if self._index >= len(self._products):
            raise StopIteration

        item = self._products[self._index]
        self._index += 1
        return item
