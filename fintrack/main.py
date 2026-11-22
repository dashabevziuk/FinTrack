"""Консольний інтерфейс FinTrack."""
from datetime import date

from . import storage
from .finance import balance, budget_status, by_category, forecast, norm
from .models import EXPENSE, INCOME, Transaction


def ask_amount(prompt):
    while True:
        try:
            value = float(input(prompt).replace(",", "."))
            if value > 0:
                return value
            print("  ! Сума має бути більшою за нуль")
        except ValueError:
            print("  ! Введіть число, наприклад 250 або 99,90")


def ask_month():
    month = input(f"Місяць РРРР-ММ [{date.today():%Y-%m}]: ") or f"{date.today():%Y-%m}"
    try:
        date.fromisoformat(month + "-01")
    except ValueError:
        raise ValueError("Некоректний місяць, потрібен формат РРРР-ММ") from None
    return month


def add(transactions, kind):
    day = input(f"Дата РРРР-ММ-ДД [{date.today()}]: ") or str(date.today())
    t = Transaction(day, ask_amount("Сума: "), kind, input("Категорія: "), input("Коментар: "))
    t.validate()
    transactions.append(t)
    print("Операцію додано.")


def show_month(transactions):
    month = ask_month()
    items = [(i, t) for i, t in enumerate(transactions, 1) if t.month == month]
    for i, t in items:
        sign = "+" if t.kind == INCOME else "-"
        print(f"  {i}. {t.day}  {sign}{t.amount:.2f}  {t.category}  {t.note}")
    if not items:
        print("  Операцій немає.")


def report(transactions, budgets):
    month = ask_month()
    income, spent, rest = balance(transactions, month)
    print(f"Звіт за {month}\n  Доходи: {income:.2f}\n  Витрати: {spent:.2f}\n  Залишок: {rest:.2f}")
    print("Витрати за категоріями:")
    for cat, total in by_category(transactions, month).items():
        print(f"  {cat:<12} {total:>9.2f}  {total / spent * 100:4.0f}%")
    for cat, limit, used, pct in budget_status(transactions, budgets, month):
        mark = "  ! перевищено" if used > limit else ""
        print(f"Бюджет {cat}: {used:.2f} з {limit:.2f} ({pct}%){mark}")


def main():
    transactions, budgets = storage.load()
    print("FinTrack — облік особистих фінансів")
    while True:
        print("\n1. Дохід  2. Витрата  3. Операції за місяць  4. Звіт  5. Бюджет категорії\n"
              "6. Прогноз витрат  7. Видалити операцію  0. Вихід")
        c = input("> ")
        try:
            if c == "1":
                add(transactions, INCOME)
            elif c == "2":
                add(transactions, EXPENSE)
            elif c == "3":
                show_month(transactions)
            elif c == "4":
                report(transactions, budgets)
            elif c == "5":
                budgets[norm(input("Категорія: "))] = ask_amount("Ліміт на місяць: ")
                print("Бюджет збережено.")
            elif c == "6":
                month = f"{date.today():%Y-%m}"
                print(f"Прогноз витрат за {month}: {forecast(transactions, month, date.today()):.2f}")
            elif c == "7":
                n = input("Номер операції: ")
                if not n.isdigit() or not 1 <= int(n) <= len(transactions):
                    raise ValueError("Операції з таким номером немає")
                transactions.pop(int(n) - 1)
                print("Операцію видалено.")
            elif c == "0":
                break
            storage.save(transactions, budgets)
        except ValueError as err:
            print(f"  ! Помилка: {err}")


if __name__ == "__main__":
    main()
