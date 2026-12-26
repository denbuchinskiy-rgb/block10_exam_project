"""Сохранение PNG-графиков (без GUI-зависимости)."""
import matplotlib
matplotlib.use("Agg")            # безопасно для скриптов VS Code
import matplotlib.pyplot as plt


def save_daily_chart(daily, path) -> None:
    ax = daily.plot(x="order_date", y="order_value_rub", kind="line",
                    marker="o", figsize=(8, 3), legend=False,
                    title="Стоимость заказов по дням")
    ax.set_xlabel("Дата")
    ax.set_ylabel("Рубли")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(path, dpi=120)
    plt.close()


def save_category_chart(by_category, path) -> None:
    ax = by_category.plot(x="category", y="order_value_rub", kind="bar",
                          figsize=(7, 3), legend=False,
                          title="Стоимость заказов по категориям")
    ax.set_xlabel("Категория")
    ax.set_ylabel("Рубли")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(path, dpi=120)
    plt.close()