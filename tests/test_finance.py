from datetime import date

from fintrack.finance import balance, budget_status, by_category, forecast
from fintrack.models import EXPENSE, INCOME, Transaction


def data():
    return [Transaction("2026-11-01", 18000, INCOME, "Стипендія і робота"),
            Transaction("2026-11-03", 5200, EXPENSE, "Продукти"),
            Transaction("2026-11-05", 1800, EXPENSE, "Кафе"),
            Transaction("2026-11-08", 900, EXPENSE, "Транспорт"),
            Transaction("2026-11-10", 2500, EXPENSE, "Комунальні")]


def test_balance_from_proposal():
    assert balance(data(), "2026-11") == (18000, 10400, 7600)


def test_categories_sorted():
    assert list(by_category(data(), "2026-11"))[:2] == ["Продукти", "Комунальні"]


def test_budget_exceeded():
    assert budget_status(data(), {"Кафе": 1500}, "2026-11") == [("Кафе", 1500, 1800, 120)]


def test_forecast():
    # 10400 грн за 15 днів листопада → 10400 / 15 · 30 = 20800
    assert forecast(data(), "2026-11", date(2026, 11, 15)) == 20800

