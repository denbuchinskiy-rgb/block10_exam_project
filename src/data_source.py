"""Загрузка заказов из CSV предыдущих уроков или генерация автономного набора."""
from pathlib import Path
import pandas as pd

from . import config

# Источники для урока 10.8 (как в ноутбуке)
LESSON08_SOURCES = [
    Path("block10_lesson03_shop_output/data/staging/orders.csv"),
    Path("block10_lesson02_shop_output/data/mart/orders_master.csv"),
    Path("block10_lesson07_shop_output/data/raw/orders.csv"),
    Path("block10_lesson05_shop_solved_output/data/raw/orders.csv"),
    Path("block10_lesson04_shop_solved_output/data/raw/orders.csv"),
]

# Источники для урока 10.9 (сначала — результат 10.8)
LESSON09_SOURCES = [
    Path("block10_lesson08_shop_output/data/orders_clean.csv"),
    Path("block10_lesson03_shop_output/data/staging/orders.csv"),
    Path("block10_lesson02_shop_output/data/mart/orders_master.csv"),
]


def generate_sample_orders(n_orders: int = config.N_ORDERS) -> pd.DataFrame:
    """Сгенерировать автономный учебный набор из 40 заказов."""
    rows = []
    for i in range(n_orders):
        product_id, category, price = config.CATALOG[i % len(config.CATALOG)]
        quantity = 1 + i % 3
        rows.append({
            "order_id": f"O{i + 1:05d}",
            "product_id": product_id,
            "category": category,
            "city": config.CITIES[i % len(config.CITIES)],
            "order_date": (
                pd.Timestamp("2026-09-01") + pd.Timedelta(days=i // 3)
            ).strftime("%Y-%m-%d"),
            "quantity": quantity,
            "order_value_rub": price * quantity,
        })
    return pd.DataFrame(rows)


def load_orders(source_override: str | None = None,
                sources: list[Path] | None = None) -> pd.DataFrame:
    """
    Прочитать CSV с заказами.
    Если source_override задан — берём его (и проверяем существование).
    Иначе — первый существующий из sources, иначе генерируем набор.
    """
    if sources is None:
        sources = LESSON08_SOURCES

    if source_override:
        source_path = Path(source_override)
        if not source_path.exists():
            raise FileNotFoundError(f"Указанный файл не найден: {source_path}")
    else:
        source_path = next((p for p in sources if p.exists()), None)

    if source_path is not None:
        orders = pd.read_csv(source_path)
        print(f"Источник: {source_path}")
    else:
        orders = generate_sample_orders()
        print("Источник: автономные учебные заказы")

    print(f"Строк загружено: {len(orders)}")
    return orders