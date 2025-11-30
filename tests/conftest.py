from __future__ import annotations

# --- добавляем КОРЕНЬ проекта в PYTHONPATH ---
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
# --- конец добавления ---

import pytest  # noqa: E402

from src.category import Category  # noqa: E402
from src.product import Product  # noqa: E402


@pytest.fixture(autouse=True)
def reset_counters():
    Category.category_count = 0
    Category.product_count = 0
    yield
    Category.category_count = 0
    Category.product_count = 0


@pytest.fixture
def sample_products():
    return [
        Product("A", "desc A", 10.50, 2),
        Product("B", "desc B", 99.99, 1),
        Product("C", "desc C", 0, 0),
    ]
