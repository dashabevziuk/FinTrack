"""Збереження операцій і бюджетів у JSON-файл."""
import json
from dataclasses import asdict
from pathlib import Path

from .models import Transaction

FILE = Path.home() / "fintrack.json"


def save(transactions, budgets, path=FILE):
    data = {"transactions": [asdict(t) for t in transactions], "budgets": budgets}
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def load(path=FILE):
    if not path.exists():
        return [], {}
    data = json.loads(path.read_text(encoding="utf-8"))
    return [Transaction(**t) for t in data["transactions"]], data["budgets"]
