"""Charge le dataset Olist dans PostgreSQL.

Idempotent : recrée le schéma puis recharge toutes les tables.
Usage : uv run python scripts/load_olist.py
"""

import os
import time
from pathlib import Path

import psycopg
from dotenv import load_dotenv
from psycopg import sql

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
SCHEMA_FILE = ROOT / "sql" / "schema.sql"

# (table, fichier CSV, colonnes cibles dans l'ordre du CSV ; None = toutes)
# Ordre = dépendances : les tables référencées sont chargées en premier.
TABLES: list[tuple[str, str, list[str] | None]] = [
    ("customers", "olist_customers_dataset.csv", None),
    ("sellers", "olist_sellers_dataset.csv", None),
    ("category_translation", "product_category_name_translation.csv", None),
    (
        "products",
        "olist_products_dataset.csv",
        [
            "product_id",
            "product_category_name",
            "product_name_length",
            "product_description_length",
            "product_photos_qty",
            "product_weight_g",
            "product_length_cm",
            "product_height_cm",
            "product_width_cm",
        ],
    ),
    (
        "geolocation",
        "olist_geolocation_dataset.csv",
        [
            "geolocation_zip_code_prefix",
            "geolocation_lat",
            "geolocation_lng",
            "geolocation_city",
            "geolocation_state",
        ],
    ),
    ("orders", "olist_orders_dataset.csv", None),
    ("order_items", "olist_order_items_dataset.csv", None),
    ("order_payments", "olist_order_payments_dataset.csv", None),
    ("order_reviews", "olist_order_reviews_dataset.csv", None),
]


def copy_csv(conn: psycopg.Connection, table: str, path: Path, columns: list[str] | None) -> int:
    """Charge un CSV dans olist.<table> via COPY et renvoie le nombre de lignes."""
    target = sql.Identifier("olist", table)
    if columns:
        target = sql.SQL("{} ({})").format(target, sql.SQL(", ").join(map(sql.Identifier, columns)))
    query = sql.SQL("COPY {} FROM STDIN WITH (FORMAT csv, HEADER true)").format(target)

    with conn.cursor() as cur:
        with cur.copy(query) as copy, path.open("rb") as f:
            while chunk := f.read(1024 * 1024):
                copy.write(chunk)
        cur.execute(sql.SQL("SELECT count(*) FROM {}").format(sql.Identifier("olist", table)))
        return cur.fetchone()[0]


def main() -> None:
    load_dotenv()
    database_url = os.environ["DATABASE_URL"]

    start = time.perf_counter()
    # Une seule transaction : soit tout est chargé, soit rien.
    with psycopg.connect(database_url) as conn:
        conn.execute(SCHEMA_FILE.read_text())
        for table, filename, columns in TABLES:
            rows = copy_csv(conn, table, RAW_DIR / filename, columns)
            print(f"{table:<22} {rows:>10,} lignes")

    print(f"Terminé en {time.perf_counter() - start:.1f} s")


if __name__ == "__main__":
    main()
