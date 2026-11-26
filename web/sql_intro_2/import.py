#!/usr/bin/env python3
"""
Импорт данных в SQLite:
  1) schema.sql        — структура таблиц
  2) dicts.sql         — справочники stores + products
  3) 11111111.csv      — операции (operations)
"""

import sqlite3
import csv
from pathlib import Path

# ---------- конфигурация ----------
DB_PATH    = "warehouse.db"
SCHEMA_SQL = "schema.sql"
DICTS_SQL  = "dicts.sql"
CSV_PATH   = "data_ops.csv"


# ---------- вспомогательные ----------
def run_sql_file(conn: sqlite3.Connection, path: str) -> None:
    """Выполняет .sql-файл целиком (executescript)."""
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"не найден SQL-файл: {path}")
    sql = p.read_text(encoding="utf-8")
    if not sql.strip():
        raise ValueError(f"пустой SQL-файл: {path}")
    conn.executescript(sql)
    print(f"[OK] применён {path}")


def normalize_date(s: str) -> str:
    """
    Приводит дату к ISO YYYY-MM-DD.
    Поддерживает: '2025-09-01', '2025-09-01 00:00:00',
                  '09/01/2025' (DD/MM/YYYY), '01.09.2025'.
    """
    s = s.strip()
    if not s:
        raise ValueError("пустая дата")

    # уже ISO (возможно с временем)
    if len(s) >= 10 and s[4] == "-" and s[7] == "-":
        return s[:10]

    # DD/MM/YYYY или DD.MM.YYYY
    for sep in ("/", "."):
        if sep in s:
            parts = s.split(sep)
            if len(parts) == 3:
                d, m, y = parts
                return f"{y}-{int(d):02d}-{int(m):02d}"

    raise ValueError(f"не удалось распознать дату: {s!r}")


def load_operations_from_csv(conn: sqlite3.Connection, csv_path: str) -> int:
    """
    Читает CSV с операциями и вставляет в operations.
    Колонки определяются по заголовку (рус/англ).
    """
    aliases = {
        "id":             ["id", "ID операции", "movement_id"],
        "op_date":        ["op_date", "Дата", "movement_date", "date"],
        "store_id":       ["store_id", "ID магазина", "store"],
        "product_id":     ["product_id", "Артикул", "article"],
        "packs_qty":      ["packs_qty", "Количество упаковок, шт",
                           "Количество", "qty"],
        "operation_type": ["operation_type", "Тип операции", "type"],
    }

    p = Path(csv_path)
    if not p.exists():
        raise FileNotFoundError(f"не найден CSV: {csv_path}")

    with open(p, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError(f"{csv_path} пустой или без заголовка")

        # каноническое имя -> реальный заголовок в CSV
        colmap = {}
        for canon, opts in aliases.items():
            for opt in opts:
                if opt in reader.fieldnames:
                    colmap[canon] = opt
                    break
            else:
                raise ValueError(
                    f"В {csv_path} нет колонки для '{canon}'. "
                    f"Есть: {reader.fieldnames}"
                )

        rows = []
        for i, row in enumerate(reader, start=2):  # 2 — строка после заголовка
            try:
                op_id          = int(row[colmap["id"]])
                op_date        = normalize_date(row[colmap["op_date"]])
                store_id       = row[colmap["store_id"]].strip()
                product_id     = int(row[colmap["product_id"]])
                packs_qty      = int(row[colmap["packs_qty"]])
                operation_type = row[colmap["operation_type"]].strip()
            except (ValueError, KeyError) as e:
                raise ValueError(
                    f"Ошибка в строке {i} ({csv_path}): {e} | {row}"
                )

            rows.append((
                op_id, op_date, store_id,
                product_id, packs_qty, operation_type
            ))

    conn.executemany(
        """INSERT INTO operations
           (id, op_date, store_id, product_id, packs_qty, operation_type)
           VALUES (?, ?, ?, ?, ?, ?)""",
        rows,
    )
    conn.commit()
    print(f"[OK] загружено {len(rows)} операций из {csv_path}")
    return len(rows)


# ---------- main ----------
def main():
    # 1) свежая БД
    if Path(DB_PATH).exists():
        Path(DB_PATH).unlink()
        print(f"[--] удалена старая {DB_PATH}")

    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")

    try:
        # 2) схема
        run_sql_file(conn, SCHEMA_SQL)

        # 3) справочники
        run_sql_file(conn, DICTS_SQL)

        # 4) операции из CSV
        load_operations_from_csv(conn, CSV_PATH)

        # 5) контрольные счётчики
        print("\n--- Итог ---")
        for tbl in ("stores", "products", "operations"):
            n = conn.execute(f"SELECT COUNT(*) FROM {tbl}").fetchone()[0]
            print(f"{tbl:15s}: {n}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()