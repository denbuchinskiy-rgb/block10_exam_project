"""Фильтрация заказов по периоду, категории и городу (урок 10.9)."""
import pandas as pd


def apply_filters(orders: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    filtered = orders[
        (orders["order_date"] >= cfg["date_from"]) &
        (orders["order_date"] <= cfg["date_to"])
    ].copy()

    if cfg.get("category", "Все") != "Все":
        filtered = filtered[filtered["category"] == cfg["category"]]

    if cfg.get("city", "Все") != "Все":
        filtered = filtered[filtered["city"] == cfg["city"]]

    if filtered.empty:
        raise ValueError("По выбранным фильтрам заказов нет")
    return filtered