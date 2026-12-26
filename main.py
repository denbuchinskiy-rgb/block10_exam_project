"""Точка входа: запуск уроков 10.8 / 10.9 из VS Code."""
import argparse

from src import lesson08, lesson09


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="BI-аналитика интернет-магазина (блок 10, уроки 10.8–10.9)")
    p.add_argument("lesson", choices=["08", "09", "all"],
                   help="Какой урок запустить (08, 09 или all — оба подряд)")
    p.add_argument("--source", default=None,
                   help="Путь к CSV с заказами (необязательно)")
    p.add_argument("--category", default=None,
                   help="Фильтр по категории (только для урока 09)")
    p.add_argument("--city", default=None,
                   help="Фильтр по городу (только для урока 09)")
    p.add_argument("--date-from", default=None,
                   help="Дата начала YYYY-MM-DD (только для урока 09)")
    p.add_argument("--date-to", default=None,
                   help="Дата конца YYYY-MM-DD (только для урока 09)")
    return p.parse_args()


def main() -> None:
    args = parse_args()

    if args.lesson in ("08", "all"):
        print("=" * 60)
        print("Урок 10.8 — BI-аналитика интернет-магазина")
        print("=" * 60)
        lesson08.run(source_override=args.source)

    if args.lesson in ("09", "all"):
        print("=" * 60)
        print("Урок 10.9 — BI-отчёт интернет-магазина")
        print("=" * 60)
        overrides = {}
        if args.category: overrides["category"] = args.category
        if args.city: overrides["city"] = args.city
        if args.date_from: overrides["date_from"] = args.date_from
        if args.date_to: overrides["date_to"] = args.date_to
        lesson09.run(source_override=args.source,
                     report_config_override=overrides or None)


if __name__ == "__main__":
    main()