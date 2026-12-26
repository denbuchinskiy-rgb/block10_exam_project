"""Очистка таблицы заказов: типы, пропуски, дубли."""
import pandas as pd

from . import config


def clean_orders(orders: pd.DataFrame) -> pd.DataFrame:
    """Оставить обязательные поля и убрать некорректные строки."""
    orders = orders[config.ORDER_COLUMNS].copy()

    orders["order_date"] = pd.to_datetime(orders["order_date"], errors="coerce")
    orders["quantity"] = pd.to_numeric(orders["quantity"], errors="coerce")
    orders["order_value_rub"] = pd.to_numeric(orders["order_value_rub"], errors="coerce")

    orders = orders.dropna(subset=config.ORDER_COLUMNS)
    orders = orders[(orders["quantity"] > 0) & (orders["order_value_rub"] > 0)]
    orders = orders.drop_duplicates("order_id").copy()

    if orders.empty:
        raise ValueError("Нет корректных заказов для BI-аналитики")

    orders["order_date"] = orders["order_date"].dt.strftime("%Y-%m-%d")
    return orders