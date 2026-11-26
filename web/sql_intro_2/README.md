
python -m venv

SELECT * from operations LIMIT 10;
SELECT * from operations WHERE operation_type='Продажа' LIMIT 10;

-- магазины по районам
SELECT district, store_id, address FROM stores ORDER BY district, store_id;

-- магазины по районам
SELECT district, COUNT(*) AS stores_count
FROM stores GROUP BY district ORDER BY district;

-- сумма всех продаж
SELECT
    SUM(o.packs_qty * p.price_per_pack) AS revenue
FROM operations o, products p
WHERE p.product_id = o.product_id AND o.operation_type = 'Продажа';


-- сумма продаж всех товаров быт химии
SELECT SUM(o.packs_qty * p.price_per_pack) AS revenue
FROM operations o, products p
WHERE p.product_id = o.product_id AND o.operation_type = 'Продажа' AND p.department = 'Бытовая химия';


-- поступления во всех магазины северного района, штук
SELECT SUM(o.packs_qty) AS packs
FROM operations o, stores s
WHERE o.operation_type = 'Поступление' AND s.district = 'Северный' AND s.store_id = o.store_id;


-- поступления во всех магазины северного района, сумма
SELECT SUM(o.packs_qty * p.price_per_pack) AS revenue
FROM operations o, stores s, products p
WHERE s.store_id = o.store_id AND p.product_id = o.product_id AND
    o.operation_type = 'Поступление' AND s.district = 'Северный';


-- Топ-5 товаров по выручке от продаж
SELECT p.product_name, SUM(o.packs_qty * p.price_per_pack) AS revenue
FROM operations o, products p
WHERE p.product_id = o.product_id AND o.operation_type = 'Продажа'
GROUP BY p.product_id, p.product_name
ORDER BY revenue DESC
LIMIT 5;


-- продажи по районам
SELECT s.district, SUM(o.packs_qty * p.price_per_pack) AS revenue
FROM operations o, stores s, products p
WHERE s.store_id = o.store_id AND p.product_id = o.product_id AND o.operation_type = 'Продажа'
GROUP BY s.district
ORDER BY revenue DESC;


-- все продажи раздела "быт химия"; с объемом и суммой
SELECT
    o.op_date,
    p.product_name,
    o.packs_qty,
    o.packs_qty * p.price_per_pack AS revenue
FROM operations o, products p
WHERE o.operation_type = 'Продажа' AND p.department = 'Бытовая химия' AND p.product_id = o.product_id
ORDER BY o.op_date;


-- все продажи раздела "быт химия", по дням
SELECT
    o.op_date,
    SUM(o.packs_qty * p.price_per_pack) AS revenue
FROM operations o, products p
WHERE o.operation_type = 'Продажа'
  AND p.department = 'Бытовая химия'
  AND p.product_id = o.product_id
GROUP BY o.op_date
ORDER BY o.op_date;



-- Вопрос ЕГЭ (задача 31211 с https://kompege.ru)
SELECT
    SUM(o.packs_qty * p.units_per_pack) / 1000.0 AS total_liters
FROM operations o
JOIN stores   s ON s.store_id   = o.store_id
JOIN products p ON p.product_id = o.product_id
WHERE o.operation_type = 'Поступление'
  AND s.address LIKE '%Лермонтова%'
  AND p.product_name LIKE 'Ополаскиватель для белья%'
  AND o.op_date BETWEEN '2025-09-21' AND '2025-09-29';
