"""Сценарий урока 10.9 — BI-отчёт интернет-магазина."""
import json
import pandas as pd

from . import (config, data_source, cleaning, metrics,
               charts, filters, insights, report_builder)


def _build_report_config(orders: pd.DataFrame) -> dict:
    cfg = dict(config.DEFAULT_REPORT_CONFIG)
    cfg["date_from"] = orders["order_date"].min()
    cfg["date_to"] = orders["order_date"].max()
    return cfg


def run(source_override: str | None = None,
        report_config_override: dict | None = None) -> dict:
    config.ensure_dirs()
    print("Папка проекта:", config.LESSON09_PROJECT.resolve())

    orders = data_source.load_orders(source_override, data_source.LESSON09_SOURCES)
    orders = cleaning.clean_orders(orders)

    cfg = _build_report_config(orders)
    if report_config_override:
        cfg.update(report_config_override)

    (config.L09_REPORTS / "report_config.json").write_text(
        json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Настройки отчёта:", cfg)

    filtered = filters.apply_filters(orders, cfg)
    print("Заказов после фильтрации:", len(filtered))

    kpi = metrics.compute_kpi(filtered)
    pd.DataFrame([kpi]).to_csv(config.L09_DATA / "kpi_cards.csv", index=False)
    print("KPI отчёта:\n", pd.DataFrame([kpi]).to_string(index=False))

    daily = metrics.daily_metrics(filtered, include_units=False)
    by_category = metrics.category_metrics(filtered)
    daily.to_csv(config.L09_DATA / "daily_metrics.csv", index=False)
    by_category.to_csv(config.L09_DATA / "category_metrics.csv", index=False)

    charts.save_daily_chart(daily, config.L09_CHARTS / "daily.png")
    charts.save_category_chart(by_category, config.L09_CHARTS / "categories.png")
    print("Графики сохранены в", config.L09_CHARTS)

    top_category = by_category.iloc[0]["category"]
    details = (filtered[filtered["category"] == top_category][[
        "order_id", "order_date", "city", "product_id", "quantity", "order_value_rub"
    ]].sort_values("order_value_rub", ascending=False))
    details.to_csv(config.L09_DATA / "top_category_orders.csv", index=False)
    print("Детализация по категории:", top_category)

    insight_list = insights.build_insights(cfg, kpi, top_category)
    (config.L09_REPORTS / "business_insights.json").write_text(
        json.dumps(insight_list, ensure_ascii=False, indent=2), encoding="utf-8")
    for sentence in insight_list:
        print("•", sentence)

    html_text = report_builder.build_html(
        cfg, kpi, insight_list, by_category, details, top_category)
    report_path = config.L09_REPORTS / "bi_report.html"
    report_path.write_text(html_text, encoding="utf-8")
    print("HTML-отчёт создан:", report_path.resolve())

    _run_tests(filtered, daily, by_category, kpi, report_path)
    return {"orders": orders, "filtered": filtered, "kpi": kpi,
            "daily": daily, "by_category": by_category, "details": details,
            "top_category": top_category, "config": cfg,
            "insights": insight_list, "report_path": report_path}


def _run_tests(filtered, daily, by_category, kpi, report_path) -> None:
    assert int(daily["orders_count"].sum()) == len(filtered)
    total = float(filtered["order_value_rub"].sum())
    assert abs(float(daily["order_value_rub"].sum()) - total) < 0.01 \
        and abs(float(by_category["order_value_rub"].sum()) - total) < 0.01 \
        and abs(kpi["order_value_rub"] - total) < 0.01
    assert report_path.exists() \
        and (config.L09_CHARTS / "daily.png").exists() \
        and (config.L09_CHARTS / "categories.png").exists()
    print("✅ Пройдены 3 итоговые проверки")