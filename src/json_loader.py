from __future__ import annotations

import json
from pathlib import Path
from typing import List

from .category import Category
from .product import Product


def load_categories_from_json(json_path: str | Path) -> List[Category]:
    """
    Читает products.json и создаёт список Category с вложенными Product.
    """
    path = Path(json_path)
    data = json.loads(path.read_text(encoding="utf-8"))

    categories: List[Category] = []
    for cat in data:
        products = [
            Product(
                name=p["name"],
                description=p["description"],
                price=p["price"],
                quantity=p["quantity"],
            )
            for p in cat.get("products", [])
        ]
        categories.append(
            Category(
                name=cat["name"],
                description=cat["description"],
                products=products,
            )
        )
    return categories
