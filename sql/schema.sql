-- Schéma Olist : à relancer sans risque (idempotent)
-- Les tables sont recréées dans un schéma dédié "olist"

DROP SCHEMA IF EXISTS olist CASCADE;
CREATE SCHEMA olist;

-- ---------- Tables de référence ----------

CREATE TABLE olist.customers (
    customer_id               TEXT PRIMARY KEY,
    customer_unique_id        TEXT NOT NULL,
    customer_zip_code_prefix  TEXT NOT NULL,
    customer_city             TEXT NOT NULL,
    customer_state            CHAR(2) NOT NULL
);

CREATE TABLE olist.sellers (
    seller_id               TEXT PRIMARY KEY,
    seller_zip_code_prefix  TEXT NOT NULL,
    seller_city             TEXT NOT NULL,
    seller_state            CHAR(2) NOT NULL
);

CREATE TABLE olist.category_translation (
    product_category_name          TEXT PRIMARY KEY,
    product_category_name_english  TEXT NOT NULL
);

CREATE TABLE olist.products (
    product_id                  TEXT PRIMARY KEY,
    product_category_name       TEXT,
    product_name_length         INTEGER,
    product_description_length  INTEGER,
    product_photos_qty          INTEGER,
    product_weight_g            INTEGER,
    product_length_cm           INTEGER,
    product_height_cm           INTEGER,
    product_width_cm            INTEGER
);

CREATE TABLE olist.geolocation (
    id                           BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    geolocation_zip_code_prefix  TEXT NOT NULL,
    geolocation_lat              DOUBLE PRECISION NOT NULL,
    geolocation_lng              DOUBLE PRECISION NOT NULL,
    geolocation_city             TEXT NOT NULL,
    geolocation_state            CHAR(2) NOT NULL
);

-- ---------- Commandes et tables liées ----------

CREATE TABLE olist.orders (
    order_id                       TEXT PRIMARY KEY,
    customer_id                    TEXT NOT NULL REFERENCES olist.customers (customer_id),
    order_status                   TEXT NOT NULL,
    order_purchase_timestamp       TIMESTAMP NOT NULL,
    order_approved_at              TIMESTAMP,
    order_delivered_carrier_date   TIMESTAMP,
    order_delivered_customer_date  TIMESTAMP,
    order_estimated_delivery_date  TIMESTAMP NOT NULL
);

CREATE TABLE olist.order_items (
    order_id             TEXT NOT NULL REFERENCES olist.orders (order_id),
    order_item_id        INTEGER NOT NULL,
    product_id           TEXT NOT NULL REFERENCES olist.products (product_id),
    seller_id            TEXT NOT NULL REFERENCES olist.sellers (seller_id),
    shipping_limit_date  TIMESTAMP NOT NULL,
    price                NUMERIC(10, 2) NOT NULL CHECK (price >= 0),
    freight_value        NUMERIC(10, 2) NOT NULL CHECK (freight_value >= 0),
    PRIMARY KEY (order_id, order_item_id)
);

CREATE TABLE olist.order_payments (
    order_id              TEXT NOT NULL REFERENCES olist.orders (order_id),
    payment_sequential    INTEGER NOT NULL,
    payment_type          TEXT NOT NULL,
    payment_installments  INTEGER NOT NULL,
    payment_value         NUMERIC(10, 2) NOT NULL,
    PRIMARY KEY (order_id, payment_sequential)
);

CREATE TABLE olist.order_reviews (
    review_id                TEXT NOT NULL,
    order_id                 TEXT NOT NULL REFERENCES olist.orders (order_id),
    review_score             SMALLINT NOT NULL CHECK (review_score BETWEEN 1 AND 5),
    review_comment_title     TEXT,
    review_comment_message   TEXT,
    review_creation_date     TIMESTAMP NOT NULL,
    review_answer_timestamp  TIMESTAMP NOT NULL,
    PRIMARY KEY (review_id, order_id)
);

-- ---------- Index sur les colonnes de jointure ----------

CREATE INDEX idx_orders_customer      ON olist.orders (customer_id);
CREATE INDEX idx_items_product        ON olist.order_items (product_id);
CREATE INDEX idx_items_seller         ON olist.order_items (seller_id);
CREATE INDEX idx_reviews_order        ON olist.order_reviews (order_id);
CREATE INDEX idx_customers_unique     ON olist.customers (customer_unique_id);
CREATE INDEX idx_geolocation_zip      ON olist.geolocation (geolocation_zip_code_prefix);
