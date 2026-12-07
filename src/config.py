import os

from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "127.0.0.1"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "database": os.getenv("DB_NAME", "product_price_analysis"),
    "username": os.getenv("DB_USER", "price_app"),
    "password": os.getenv("DB_PASSWORD", ""),
}