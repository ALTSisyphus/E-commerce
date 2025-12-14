from __future__ import annotations

from typing import Iterable, List, Optional

from .product import Product


class Category:
    """Категория товаров.

    Атрибуты экземпляра:
        name: Название категории.
        description: Описание категории.

    Приватные атрибуты:
        __products: Список товаров категории.

    Атрибуты класса:
        category_count: Сколько категорий создано.
        product_count: Сколько товаров (объектов Product) добавлено во все
            категории суммарно.
    """

    category_count: int = 0
    product_count: int = 0

    def __init__(
        self,
        name: str,
        description: str,
        products: Optional[Iterable[Product]] = None,
    ) -> None:
        """Создать категорию.

        Args:
            name: Название категории.
            description: Описание категории.
            products: Начальный набор товаров.
        """

        self.name = name
        self.description = description
        self.__products: List[Product] = []

        Category.category_count += 1

        if products:
            for product in products:
                self.add_product(product)

    def add_product(self, product: Product) -> None:
        """Добавить товар в категорию.

        Args:
            product: Экземпляр :class:`src.product.Product`.

        Raises:
            TypeError: Если передан объект не типа Product.
        """

        if not isinstance(product, Product):
            raise TypeError("Можно добавлять в категорию только объекты Product")

        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """Список товаров категории в виде строки.

        Каждый товар отображается на отдельной строке, используя ``str(product)``.

        Returns:
            Многострочная строка. Для пустой категории возвращается пустая строка.
        """

        return "".join(f"{product}\n" for product in self.__products)

    def _iter_products(self) -> List[Product]:
        """Внутренний доступ к списку товаров.

        Метод используется вспомогательными классами (например, итератором).
        Наружу список не экспонируется.
        """

        return self.__products

    def __repr__(self) -> str:
        """Техническое строковое представление категории."""

        return "Category(name={!r}, products={})".format(
            self.name,
            len(self.__products),
        )

    def __str__(self) -> str:
        """Пользовательское строковое представление.

        Формат:
            ``Название категории, количество продуктов: X шт.``

        Здесь ``X`` — общее количество единиц товара на складе (сумма
        ``quantity`` по всем товарам в категории).
        """

        total_qty = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_qty} шт."
