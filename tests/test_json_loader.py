from __future__ import annotations

import json

from src.category import Category
from src.json_loader import load_categories_from_json


def test_load_categories_from_json(tmp_path):
    """Загрузчик создаёт категории и продукты, обновляя счётчики класса."""

    data = [
        {
            "name": "Смартфоны",
            "description": "Каталог смартфонов",
            "products": [
                {
                    "name": "Model A",
                    "description": "desc A",
                    "price": 10.5,
                    "quantity": 2,
                },
                {
                    "name": "Model B",
                    "description": "desc B",
                    "price": 99.99,
                    "quantity": 1,
                },
            ],
        },
        {
            "name": "Телевизоры",
            "description": "Каталог ТВ",
            "products": [
                {
                    "name": "TV-1",
                    "description": "desc",
                    "price": 123000.0,
                    "quantity": 7,
                }
            ],
        },
    ]

    path = tmp_path / "products.json"
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    # сброс счётчиков, чтобы тест был независимым
    Category.category_count = 0
    Category.product_count = 0

    cats = load_categories_from_json(path)

    assert [c.name for c in cats] == ["Смартфоны", "Телевизоры"]
    assert cats[0].description == "Каталог смартфонов"

    # products — строка, поэтому проверяем число строк
    assert len(cats[0].products.splitlines()) == 2
    assert len(cats[1].products.splitlines()) == 1

    assert Category.category_count == 2
    assert Category.product_count == 3
