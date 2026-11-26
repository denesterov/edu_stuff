PRAGMA foreign_keys = ON;

-- Справочник магазинов
CREATE TABLE IF NOT EXISTS stores (
    store_id    TEXT PRIMARY KEY,           -- M1, M2, ...
    district    TEXT NOT NULL,
    address     TEXT NOT NULL
);

-- Справочник товаров
CREATE TABLE IF NOT EXISTS products (
    product_id      INTEGER PRIMARY KEY,    -- Артикул
    department      TEXT    NOT NULL,
    product_name    TEXT    NOT NULL,
    unit            TEXT    NOT NULL,       -- мл, грамм, шт
    units_per_pack  INTEGER NOT NULL,
    price_per_pack  REAL    NOT NULL
);

-- Движение товаров
CREATE TABLE IF NOT EXISTS operations (
    id              INTEGER PRIMARY KEY,    -- ID операции
    op_date         TEXT    NOT NULL,
    store_id        TEXT    NOT NULL,
    product_id      INTEGER NOT NULL,
    packs_qty       INTEGER NOT NULL,
    operation_type  TEXT    NOT NULL CHECK (operation_type IN ('Поступление','Списание','Перемещение','Продажа')),
    FOREIGN KEY (store_id)   REFERENCES stores(store_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

CREATE INDEX IF NOT EXISTS idx_movements_date    ON operations(op_date);
CREATE INDEX IF NOT EXISTS idx_movements_store   ON operations(store_id);
CREATE INDEX IF NOT EXISTS idx_movements_product ON operations(product_id);
