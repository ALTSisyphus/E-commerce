from __future__ import annotations
from decimal import Decimal
from typing import Any, Dict, Iterable, List, Optional


class Product:
    """Класс товара интернет-магазина."""

    def __init__(self, name: str, description: str, price: Any, quantity: int) -> None:
        self.name = name
        self.description = description
        self.__price: Decimal = Decimal(str(price))
        self.quantity = int(quantity)

    @property
    def price(self) -> Decimal:
        """Геттер приватного атрибута цены."""
        return self.__price

    @price.setter
    def price(self, new_price: Any) -> None:
        """Сеттер privatного атрибута цены."""
        candidate = Decimal(str(new_price))

        if candidate <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return

        if candidate < self.__price:
            answer = input("Цена понижается. Согласны? (y/n)")
            if answer.lower() != "y":
                return

        self.__price = candidate

    @classmethod
    def new_product(
        cls,
        data: Dict[str, Any],
        existing_products: Optional[Iterable["Product"]] = None,
    ) -> "Product":
        """Создать новый товар на основе словаря."""
        name = data["name"]
        description = data["description"]
        price = data["price"]
        quantity = data["quantity"]

        if existing_products:
            for product in existing_products:
                if product.name == name:
                    product.quantity += int(quantity)
                    new_price = Decimal(str(price))
                    if new_price > product.price:
                        product.price = new_price
                    return product

        return cls(name, description, price, quantity)


class Category:
    """Класс категории товаров."""

    category_count = 0
    product_count = 0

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
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """Строковое представление списка товаров."""
        result = ""
        for product in self.__products:
            result += (
                f"{product.name}, {product.price} руб. Остаток: "
                f"{product.quantity} шт.\n"
            )
        return result


if __name__ == "__main__":
    pass
