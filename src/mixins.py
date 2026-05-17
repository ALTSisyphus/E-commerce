from __future__ import annotations


class CreationPrintMixin:
    """Миксин, который печатает информацию о созданном объекте."""

    def __init__(self, *args, **kwargs) -> None:
        super().__init__()
        print(repr(self))
