"""Пути, каталог товаров и настройки по умолчанию."""
from pathlib import Path

# Папки результатов (сохраняем поведение ноутбуков)
LESSON08_PROJECT = Path("block10_lesson08_shop_output")
LESSON09_PROJECT = Path("block10_lesson09_shop_output")

L08_DATA = LESSON08_PROJECT / "data"
L08_REPORTS = LESSON08_PROJECT / "reports"

L09_DATA = LESSON09_PROJECT / "data"
L09_REPORTS = LESSON09_PROJECT / "reports"
L09_CHARTS = L09_REPORTS / "charts"


def ensure_dirs() -> None:
    """Создать все рабочие папки, если их ещё нет."""
    for folder in (L08_DATA, L08_REPORTS, L09_DATA, L09_REPORTS, L09_CHARTS):
        folder.mkdir(parents=True, exist_ok=True)


# Автономный учебный каталог (обновлён по новому решению 10.9)
CATALOG = [
    ("P001", "книги", 500), ("P002", "книги", 900),
    ("P003", "электроника", 3000), ("P004", "электроника", 5000),
    ("P005", "дом", 350), ("P006", "дом", 700),
    ("P007", "спорт", 1500), ("P008", "спорт", 2000),
]
CITIES = ["Москва", "Казань", "Тверь", "Пермь"]
N_ORDERS = 40

ORDER_COLUMNS = [
    "order_id", "product_id", "category", "city",
    "order_date", "quantity", "order_value_rub",
]

DEFAULT_REPORT_CONFIG = {
    "title": "BI-отчёт интернет-магазина",
    "category": "Все",
    "city": "Все",
}