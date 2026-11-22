"""Розрахунки: баланс, витрати за категоріями, бюджети, прогноз."""
import calendar
from datetime import date

from .models import EXPENSE, INCOME


def norm(category):
    """Єдиний запис назви категорії: «  кафе » → «Кафе»."""
    return category.strip().capitalize()


def balance(transactions, month):
    """(доходи, витрати, залишок) за місяць РРРР-ММ."""
    income = sum(t.amount for t in transactions if t.month == month and t.kind == INCOME)
    spent = sum(t.amount for t in transactions if t.month == month and t.kind == EXPENSE)
    return income, spent, income - spent


def by_category(transactions, month):
    """Витрати за категоріями, від найбільшої до найменшої."""
    totals = {}
    for t in transactions:
        if t.month == month and t.kind == EXPENSE:
            totals[norm(t.category)] = totals.get(norm(t.category), 0) + t.amount
    return dict(sorted(totals.items(), key=lambda kv: kv[1], reverse=True))


def budget_status(transactions, budgets, month):
    """Список (категорія, ліміт, витрачено, відсоток) для кожного бюджету."""
    totals = by_category(transactions, month)
    return [(cat, limit, totals.get(cat, 0), round(totals.get(cat, 0) / limit * 100))
            for cat, limit in budgets.items()]


def forecast(transactions, month, today):
    """Прогноз витрат до кінця місяця за середніми витратами на день."""
    year, mon = map(int, month.split("-"))
    days = calendar.monthrange(year, mon)[1]
    passed = today.day if (today.year, today.month) == (year, mon) else days
    spent = balance(transactions, month)[1]
    return round(spent / passed * days, 2)
