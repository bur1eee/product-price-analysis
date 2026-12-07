import streamlit as st

from src.database import load_price_data, load_price_history

st.set_page_config(
    page_title="Сравнение цен",
    page_icon="🛒",
    layout="wide",
)

st.title("🛒 Сравнение цен на продукты")
st.caption("Дашборд получает цены из MySQL.")

try:
    df = load_price_data()
except Exception:
    st.error(
        "Не удалось загрузить данные. "
        "Проверь, что MySQL запущен и настройки подключения верны."
    )
    st.stop()

if df.empty:
    st.info("В базе пока нет цен.")
    st.stop()

# Стоимость корзины по последним ценам
basket = (
    df.groupby("store_name")["price"]
    .sum()
    .sort_values()
)

st.subheader("Стоимость всей корзины")

col1, col2, col3 = st.columns(3)
col1.metric("Самая дешёвая корзина", f"{basket.iloc[0]:.0f} ₽")
col2.metric("Самый дорогой вариант", f"{basket.iloc[-1]:.0f} ₽")
col3.metric("Разница", f"{basket.iloc[-1] - basket.iloc[0]:.0f} ₽")

st.bar_chart(basket, y_label="Цена, ₽")

st.subheader("Сравнение по товарам")

price_table = df.pivot_table(
    index=["product_name", "unit"],
    columns="store_name",
    values="price",
    aggfunc="first",
).reset_index()

price_table.columns.name = None
store_columns = [
    column for column in price_table.columns
    if column not in ["product_name", "unit"]
]

price_table["Самый дешёвый магазин"] = price_table[store_columns].idxmin(axis=1)

st.dataframe(price_table, use_container_width=True, hide_index=True)

st.subheader("История цены товара")

df["product_label"] = df["product_name"] + ", " + df["unit"]
selected_product = st.selectbox(
    "Выбери товар",
    sorted(df["product_label"].unique()),
)

selected_row = df[df["product_label"] == selected_product].iloc[0]

history = load_price_history(
    selected_row["product_name"],
    selected_row["unit"],
)

if history.empty:
    st.info("Для этого товара пока нет истории цен.")
else:
    history_chart = history.pivot(
        index="observed_at",
        columns="store_name",
        values="price",
    ).sort_index()

    st.line_chart(history_chart, y_label="Цена, ₽")
    st.caption("Исторические цены в графике — тестовые.")

df["product_label"] = df["product_name"] + ", " + df["unit"]
selected_product = st.selectbox(
    "Выбери товар",
    sorted(df["product_label"].unique()),
    key = "history_product",
)

selected_prices = df[df["product_label"] == selected_product]
chart_data = selected_prices.set_index("store_name")["price"]

st.bar_chart(chart_data, y_label="Цена, ₽")