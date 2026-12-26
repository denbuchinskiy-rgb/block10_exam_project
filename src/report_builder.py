"""Сборка HTML-отчёта для руководителя."""
from html import escape
import pandas as pd


def build_html(cfg: dict, kpi: dict, insights: list[str],
               by_category: pd.DataFrame,
               details: pd.DataFrame, top_category: str) -> str:
    insight_list = "".join(f"<li>{escape(t)}</li>" for t in insights)
    return f"""<!doctype html>
<html lang="ru"><head><meta charset="utf-8">
<title>{escape(cfg['title'])}</title>
<style>
body {{font-family:Arial,sans-serif;max-width:960px;margin:30px auto;line-height:1.5}}
table {{border-collapse:collapse;width:100%}} th,td {{border:1px solid #ddd;padding:7px}}
th {{background:#eee}} img {{max-width:100%}}
</style></head><body>
<h1>{escape(cfg['title'])}</h1>
<p>Период: {escape(cfg['date_from'])} — {escape(cfg['date_to'])}</p>
<p>Категория: {escape(cfg['category'])}; город: {escape(cfg['city'])}</p>
<h2>Основные показатели</h2>
{pd.DataFrame([kpi]).to_html(index=False)}
<h2>Выводы</h2><ul>{insight_list}</ul>
<h2>Динамика заказов</h2><img src="charts/daily.png" alt="Динамика заказов">
<h2>Сравнение категорий</h2><img src="charts/categories.png" alt="Категории товаров">
<h2>Таблица по категориям</h2>{by_category.to_html(index=False)}
<h2>Детализация категории «{escape(str(top_category))}»</h2>
{details.head(20).to_html(index=False)}
<p><small>Стоимость оформленных заказов — не подтверждённая выручка.</small></p>
</body></html>"""