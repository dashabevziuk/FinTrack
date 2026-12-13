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



def test_bug1_category_case_and_spaces():
    """BUG-1: «кафе», «Кафе » і «Кафе» — одна категорія; бюджет має враховувати всі."""
    items = [Transaction("2026-11-05", 900, EXPENSE, "Кафе"),
             Transaction("2026-11-12", 600, EXPENSE, "кафе"),
             Transaction("2026-11-20", 300, EXPENSE, "Кафе ")]
    assert by_category(items, "2026-11") == {"Кафе": 1800}
    assert budget_status(items, {"Кафе": 1500}, "2026-11")[0][2:] == (1800, 120)
