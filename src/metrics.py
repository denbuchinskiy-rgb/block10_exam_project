"""Расчёт KPI и BI-витрин (используется в обоих уроках)."""
import pandas as pd

METRIC_DEFINITIONS = {
    "orders_count": "Количество оформленных заказов",
    "units_sold": "Количество заказанных единиц товара",
    "order_value_rub": "Стоимость оформленных заказов в рублях (не выручка)",
    "avg_order_value_rub": "Средняя стоимость одного заказа в рублях",
}


def compute_kpi(orders: pd.DataFrame) -> dict:
    """Четыре KPI руководителя: заказы, товары, стоимость, средний чек."""
    return {
        "orders_count": len(orders),
        "units_sold": int(orders["quantity"].sum()),
        "order_value_rub": float(orders["order_value_rub"].sum()),
        "avg_order_value_rub": round(orders["order_value_rub"].mean(), 2),
    }


def daily_metrics(orders: pd.DataFrame, include_units: bool = True) -> pd.DataFrame:
    """Одна строка = один день. В 10.8 добавляем units_sold, в 10.9 — нет."""
    agg = {
        "orders_count": ("order_id", "count"),
        "order_value_rub": ("order_value_rub", "sum"),
    }
    if include_units:
        agg["units_sold"] = ("quantity", "sum")
    return (
        orders.groupby("order_date", as_index=False)
        .agg(**agg)
        .sort_values("order_date")
    )


def category_metrics(orders: pd.DataFrame) -> pd.DataFrame:
    return (
        orders.groupby("category", as_index=False)
        .agg(orders_count=("order_id", "count"),
             order_value_rub=("order_value_rub", "sum"))
        .sort_values("order_value_rub", ascending=False)
    )


def city_metrics(orders: pd.DataFrame) -> pd.DataFrame:
    return (
        orders.groupby("city", as_index=False)
        .agg(orders_count=("order_id", "count"),
             order_value_rub=("order_value_rub", "sum"))
        .sort_values("order_value_rub", ascending=False)
    )