"""Модель даних: фінансова операція."""
from dataclasses import dataclass
from datetime import date

INCOME, EXPENSE = "дохід", "витрата"


@dataclass
class Transaction:
    day: str            # дата у форматі РРРР-ММ-ДД
    amount: float
    kind: str           # INCOME або EXPENSE
    category: str
    note: str = ""

    def validate(self):
        try:
            date.fromisoformat(self.day)
        except ValueError:
            raise ValueError("Некоректна дата, потрібен формат РРРР-ММ-ДД") from None
        if self.amount <= 0:
            raise ValueError("Сума має бути більшою за нуль")
        if not self.category.strip():
            raise ValueError("Категорія не може бути порожньою")

    @property
    def month(self):
        return self.day[:7]                   # РРРР-ММ
