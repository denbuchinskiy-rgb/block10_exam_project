"""Сценарий урока 10.8 — BI-аналитика интернет-магазина."""
import json
import pandas as pd

from . import config, data_source, cleaning, metrics, charts


def run(source_override: str | None = None) -> dict:
    config.ensure_dirs()
    print("Папка проекта:", config.LESSON08_PROJECT.resolve())

    orders = data_source.load_orders(source_override, data_source.LESSON08_SOURCES)
    orders = cleaning.clean_orders(orders)

    orders.to_csv(config.L08_DATA / "orders_clean.csv", index=False)
    print("Корректных заказов:", len(orders))

    kpi_dict = metrics.compute_kpi(orders)
    kpi = pd.DataFrame([kpi_dict])
    print("KPI:\n", kpi.to_string(index=False))

    daily = metrics.daily_metrics(orders, include_units=True)
    category = metrics.category_metrics(orders)
    city = metrics.city_metrics(orders)

    charts.save_daily_chart(daily, config.L08_REPORTS / "daily_order_value.png")
    charts.save_category_chart(category, config.L08_REPORTS / "category_order_value.png")

    kpi.to_csv(config.L08_DATA / "kpi_summary.csv", index=False)
    daily.to_csv(config.L08_DATA / "daily_metrics.csv", index=False)
    category.to_csv(config.L08_DATA / "category_metrics.csv", index=False)
    city.to_csv(config.L08_DATA / "city_metrics.csv", index=False)

    (config.L08_DATA / "metrics_dictionary.json").write_text(
        json.dumps(metrics.METRIC_DEFINITIONS, ensure_ascii=False, indent=2),
        encoding="utf-8")

    dashboard_spec = {
        "title": "BI интернет-магазина",
        "kpi": list(kpi.columns),
        "charts": ["daily_order_value.png", "category_order_value.png"],
        "tables": ["daily_metrics.csv", "category_metrics.csv", "city_metrics.csv"],
    }
    (config.L08_REPORTS / "dashboard_spec.json").write_text(
        json.dumps(dashboard_spec, ensure_ascii=False, indent=2), encoding="utf-8")

    summary = {
        "orders_count": int(kpi.loc[0, "orders_count"]),
        "order_value_rub": float(kpi.loc[0, "order_value_rub"]),
        "top_category": str(category.iloc[0]["category"]),
        "note": "Стоимость оформленных заказов — не подтверждённая выручка",
    }
    (config.L08_REPORTS / "bi_report.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    print("Готово! KPI, витрины и отчёт:", config.LESSON08_PROJECT.resolve())
    print("Лидирующая категория:", summary["top_category"])

    _run_tests(orders, daily, category, city)
    return {"orders": orders, "kpi": kpi, "daily": daily,
            "category": category, "city": city}


def _run_tests(orders, daily, category, city) -> None:
    assert int(daily["orders_count"].sum()) == len(orders)
    total = float(orders["order_value_rub"].sum())
    assert all(abs(float(t["order_value_rub"].sum()) - total) < 0.01
               for t in (daily, category, city))
    assert all((config.L08_DATA / name).exists() for name in
               ["kpi_summary.csv", "daily_metrics.csv",
                "category_metrics.csv", "city_metrics.csv"])
    print("✅ Пройдены 3 итоговые проверки")