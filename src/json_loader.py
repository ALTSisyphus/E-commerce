from __future__ import annotations

import json
from pathlib import Path
from typing import List

from .category import Category
from .product import Product


def load_categories_from_json(json_path: str | Path) -> List[Category]:
    """Загрузить категории и товары из JSON-файла."""

    path = Path(json_path)
    data = json.loads(path.read_text(encoding="utf-8"))

    categories: List[Category] = []

    for category_data in data:
        products = [
            Product(
                name=product_data["name"],
                description=product_data["description"],
                price=product_data["price"],
                quantity=product_data["quantity"],
            )
            for product_data in category_data.get("products", [])
        ]

        categories.append(
            Category(
                name=category_data["name"],
                description=category_data["description"],
                products=products,
            )
        )

    return categories
