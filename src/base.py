from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Dict, Iterable, Optional


class BaseProduct(ABC):
    """Абстрактный базовый класс для всех товаров."""

    name: str
    description: str
    quantity: int

    @property
    @abstractmethod
    def price(self) -> Any:
        """Вернуть цену товара."""

    @price.setter
    @abstractmethod
    def price(self, new_price: Any) -> None:
        """Изменить цену товара."""

    @classmethod
    @abstractmethod
    def new_product(
        cls,
        data: Dict[str, Any],
        existing_products: Optional[Iterable["BaseProduct"]] = None,
    ) -> "BaseProduct":
        """Создать товар из словаря."""

    @abstractmethod
    def __str__(self) -> str:
        """Вернуть строковое представление товара."""

    @abstractmethod
    def __add__(self, other: Any) -> Any:
        """Сложить стоимость остатков товаров."""


class BaseNamedEntity(ABC):
    """Абстрактный базовый класс для сущностей с названием и описанием."""

    name: str
    description: str

    @abstractmethod
    def __str__(self) -> str:
        """Вернуть строковое представление сущности."""
