import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

from src.config import DB_CONFIG

connection_url = URL.create(
    "mysql+mysqlconnector",
    username=DB_CONFIG["username"],
    password=DB_CONFIG["password"],
    host=DB_CONFIG["host"],
    port=DB_CONFIG["port"],
    database=DB_CONFIG["database"],
)

engine = create_engine(connection_url, pool_pre_ping=True)

QUERY = """
WITH latest_prices AS (
    SELECT
        p.product_name,
        p.category,
        p.unit,
        s.store_name,
        s.city,
        o.price,
        o.observed_at,
        o.in_stock,
        ROW_NUMBER() OVER (
            PARTITION BY p.product_id, s.store_id
            ORDER BY o.observed_at DESC, o.observation_id DESC
        ) AS row_num
    FROM price_observations AS o
    JOIN products AS p ON p.product_id = o.product_id
    JOIN stores AS s ON s.store_id = o.store_id
)
SELECT
    product_name,
    category,
    unit,
    store_name,
    city,
    price,
    observed_at,
    in_stock
FROM latest_prices
WHERE row_num = 1
ORDER BY product_name, store_name
"""


def load_price_data():
    with engine.connect() as connection:
        return pd.read_sql(text(QUERY), connection)

def load_price_history(product_name, unit):
    query = text("""
        SELECT
            p.product_name,
            p.unit,
            s.store_name,
            o.price,
            o.observed_at
        FROM price_observations AS o
        JOIN products AS p ON p.product_id = o.product_id
        JOIN stores AS s ON s.store_id = o.store_id
        WHERE p.product_name = :product_name
          AND p.unit = :unit
        ORDER BY o.observed_at
    """)

    with engine.connect() as connection:
        return pd.read_sql(
            query,
            connection,
            params={"product_name": product_name, "unit": unit},
        )